from fastapi import FastAPI, HTTPException, Depends, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import uvicorn
from typing import List, Optional
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import our modules (will be created)
from services.auth_service import verify_firebase_token
from services.prediction_service import PredictionService
from services.pdf_service import PDFService
from services.database_service import DatabaseService
from models.schemas import (
    PredictionRequest, 
    PredictionResponse, 
    FeedbackRequest, 
    HistoryResponse
)

# Initialize FastAPI app
app = FastAPI(
    title="Academic Paper Classification API",
    description="Deep Learning-Based Academic Paper Classification System",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],  # React dev servers
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security
security = HTTPBearer()

# Initialize services
prediction_service = PredictionService()
pdf_service = PDFService()
database_service = DatabaseService()

# Dependency for authentication
async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    user = await verify_firebase_token(token)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid authentication token")
    return user

@app.get("/")
async def root():
    return {"message": "Academic Paper Classification API", "status": "running"}

@app.get("/api/health")
async def health_check():
    return {"status": "healthy", "model_loaded": prediction_service.is_model_loaded()}

@app.post("/api/predict")
async def predict_paper(
    request: PredictionRequest = None,
    file: UploadFile = File(None)
):
    """
    Predict the discipline of an academic paper.
    Accepts either text input (title + abstract) or PDF file.
    """
    try:
        if file:
            # Extract text from PDF
            text_content = await pdf_service.extract_text_from_pdf(file)
            title = text_content.get("title", "")
            abstract = text_content.get("abstract", "")
        elif request:
            title = request.title
            abstract = request.abstract
        else:
            raise HTTPException(status_code=400, detail="Either text input or PDF file is required")
        
        # Make prediction
        prediction_result = await prediction_service.predict(title, abstract)
        
        # Store in database (using anonymous user for demo)
        submission_id = await database_service.store_submission(
            user_id="anonymous",
            title=title,
            abstract=abstract,
            predictions=prediction_result["predictions"],
            confidence_scores=prediction_result["confidence_scores"]
        )
        
        return PredictionResponse(
            submission_id=submission_id,
            predictions=prediction_result["predictions"],
            confidence_scores=prediction_result["confidence_scores"],
            extracted_features=prediction_result.get("features", [])
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")

@app.post("/api/feedback")
async def submit_feedback(
    feedback: FeedbackRequest,
    current_user: dict = Depends(get_current_user)
):
    """
    Submit user feedback for model improvement.
    """
    try:
        await database_service.store_feedback(
            submission_id=feedback.submission_id,
            user_id=current_user["uid"],
            correct_label=feedback.correct_label,
            feedback_text=feedback.feedback_text
        )
        return {"message": "Feedback submitted successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to submit feedback: {str(e)}")

@app.get("/api/history")
async def get_user_history(limit: int = 50):
    """
    Get user's submission history (simplified for demo).
    """
    try:
        # For demo purposes, use anonymous user
        history = await database_service.get_user_history(
            user_id="anonymous",
            limit=limit
        )
        return {
            "history": history,
            "total": len(history)
        }
    except Exception as e:
        print(f"History error: {e}")
        # Return empty history on error
        return {
            "history": [],
            "total": 0,
            "error": str(e)
        }

@app.get("/api/labels")
async def get_supported_labels():
    """
    Get list of supported discipline labels.
    """
    return {"labels": prediction_service.get_supported_labels()}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
