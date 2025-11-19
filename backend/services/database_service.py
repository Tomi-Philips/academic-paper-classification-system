import firebase_admin
from firebase_admin import firestore
from typing import List, Dict, Optional
from datetime import datetime
import uuid
import os

class DatabaseService:
    def __init__(self):
        self.db = None
        self.initialize_firestore()
    
    def initialize_firestore(self):
        """Initialize Firestore database"""
        try:
            # Check if Firebase is initialized
            if firebase_admin._apps:
                self.db = firestore.client()
            else:
                # For development, use a mock database
                self.db = None
                print("Firestore not initialized, using mock database")
        except Exception as e:
            print(f"Firestore initialization error: {e}")
            self.db = None
    
    async def store_submission(
        self, 
        user_id: str, 
        title: str, 
        abstract: str, 
        predictions: List[str], 
        confidence_scores: List[float]
    ) -> str:
        """Store a paper submission and prediction results"""
        submission_id = str(uuid.uuid4())
        
        submission_data = {
            "submission_id": submission_id,
            "user_id": user_id,
            "title": title,
            "abstract": abstract,
            "predictions": predictions,
            "confidence_scores": confidence_scores,
            "submitted_at": datetime.utcnow(),
            "feedback_given": False,
            "correct_label": None
        }
        
        try:
            if self.db:
                # Store in Firestore
                self.db.collection('submissions').document(submission_id).set(submission_data)
            else:
                # Mock storage for development
                print(f"Mock: Stored submission {submission_id}")
            
            return submission_id
            
        except Exception as e:
            print(f"Error storing submission: {e}")
            return submission_id  # Return ID even if storage fails for development
    
    async def store_feedback(
        self, 
        submission_id: str, 
        user_id: str, 
        correct_label: str, 
        feedback_text: str = ""
    ):
        """Store user feedback for a submission"""
        feedback_data = {
            "submission_id": submission_id,
            "user_id": user_id,
            "correct_label": correct_label,
            "feedback_text": feedback_text,
            "submitted_at": datetime.utcnow()
        }
        
        try:
            if self.db:
                # Store feedback
                self.db.collection('feedback').add(feedback_data)
                
                # Update submission with feedback
                submission_ref = self.db.collection('submissions').document(submission_id)
                submission_ref.update({
                    "feedback_given": True,
                    "correct_label": correct_label
                })
            else:
                # Mock storage for development
                print(f"Mock: Stored feedback for submission {submission_id}")
                
        except Exception as e:
            print(f"Error storing feedback: {e}")
    
    async def get_user_history(self, user_id: str, limit: int = 50) -> List[Dict]:
        """Get user's submission history"""
        try:
            if self.db:
                # Query Firestore
                submissions_ref = self.db.collection('submissions')
                query = submissions_ref.where('user_id', '==', user_id).order_by('submitted_at', direction=firestore.Query.DESCENDING).limit(limit)
                
                docs = query.stream()
                history = []
                
                for doc in docs:
                    data = doc.to_dict()
                    history.append({
                        "submission_id": data.get("submission_id"),
                        "title": data.get("title"),
                        "abstract": data.get("abstract"),
                        "predictions": data.get("predictions", []),
                        "confidence_scores": data.get("confidence_scores", []),
                        "submitted_at": data.get("submitted_at"),
                        "feedback_given": data.get("feedback_given", False),
                        "correct_label": data.get("correct_label")
                    })
                
                return history
            else:
                # Mock data for development
                return [
                    {
                        "submission_id": "mock_submission_1",
                        "title": "Deep Learning for Natural Language Processing",
                        "abstract": "This paper presents a comprehensive study of deep learning techniques for NLP tasks...",
                        "predictions": ["Computer Science", "Artificial Intelligence"],
                        "confidence_scores": [0.85, 0.12],
                        "submitted_at": datetime.utcnow(),
                        "feedback_given": False,
                        "correct_label": None
                    }
                ]
                
        except Exception as e:
            print(f"Error fetching user history: {e}")
            return []
    
    async def get_dataset_stats(self) -> Dict:
        """Get dataset statistics for admin dashboard"""
        try:
            if self.db:
                # Query submissions for stats
                submissions_ref = self.db.collection('submissions')
                docs = submissions_ref.stream()
                
                total_submissions = 0
                discipline_counts = {}
                
                for doc in docs:
                    data = doc.to_dict()
                    total_submissions += 1
                    
                    # Count predictions
                    predictions = data.get("predictions", [])
                    if predictions:
                        top_prediction = predictions[0]
                        discipline_counts[top_prediction] = discipline_counts.get(top_prediction, 0) + 1
                
                return {
                    "total_submissions": total_submissions,
                    "discipline_distribution": discipline_counts,
                    "last_updated": datetime.utcnow()
                }
            else:
                # Mock stats for development
                return {
                    "total_submissions": 150,
                    "discipline_distribution": {
                        "Computer Science": 45,
                        "Physics": 30,
                        "Mathematics": 25,
                        "Biology": 20,
                        "Engineering": 15,
                        "Chemistry": 10,
                        "Medicine": 5
                    },
                    "last_updated": datetime.utcnow()
                }
                
        except Exception as e:
            print(f"Error fetching dataset stats: {e}")
            return {}
    
    async def get_feedback_data(self) -> List[Dict]:
        """Get all feedback data for model improvement"""
        try:
            if self.db:
                feedback_ref = self.db.collection('feedback')
                docs = feedback_ref.stream()
                
                feedback_data = []
                for doc in docs:
                    data = doc.to_dict()
                    feedback_data.append(data)
                
                return feedback_data
            else:
                # Mock feedback data for development
                return []
                
        except Exception as e:
            print(f"Error fetching feedback data: {e}")
            return []
