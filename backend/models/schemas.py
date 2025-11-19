from pydantic import BaseModel, Field
from typing import List, Optional, Dict
from datetime import datetime

class PredictionRequest(BaseModel):
    title: str = Field(..., description="Paper title", max_length=500)
    abstract: str = Field(..., description="Paper abstract", max_length=5000)

class PredictionResponse(BaseModel):
    submission_id: str
    predictions: List[str] = Field(..., description="Top predicted disciplines")
    confidence_scores: List[float] = Field(..., description="Confidence scores for predictions")
    extracted_features: Optional[List[str]] = Field(default=[], description="Key features extracted from text")

class FeedbackRequest(BaseModel):
    submission_id: str
    correct_label: str = Field(..., description="User-corrected discipline label")
    feedback_text: Optional[str] = Field(default="", description="Additional feedback text")

class HistoryResponse(BaseModel):
    submission_id: str
    title: str
    abstract: str
    predictions: List[str]
    confidence_scores: List[float]
    submitted_at: datetime
    feedback_given: bool = False
    correct_label: Optional[str] = None

class UserProfile(BaseModel):
    uid: str
    email: str
    display_name: Optional[str] = None
    created_at: datetime
    total_submissions: int = 0
    feedback_count: int = 0

class ModelMetrics(BaseModel):
    accuracy: float
    macro_f1: float
    per_class_metrics: Dict[str, Dict[str, float]]
    total_predictions: int
    last_updated: datetime

class DatasetStats(BaseModel):
    total_papers: int
    discipline_distribution: Dict[str, int]
    avg_title_length: float
    avg_abstract_length: float
    last_processed: datetime
