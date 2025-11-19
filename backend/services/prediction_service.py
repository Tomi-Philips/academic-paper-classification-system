import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import numpy as np
from typing import List, Dict, Tuple
import pickle
import os
import re
import json
import joblib
from sklearn.preprocessing import LabelEncoder

class PredictionService:
    def __init__(self):
        self.model = None
        self.tokenizer = None
        self.label_encoder = None
        self.vectorizer = None
        self.classifier = None
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        self.max_length = 512
        self.model_loaded = False
        self.model_type = None
        
        # Define discipline labels (will be updated based on dataset)
        self.discipline_labels = [
            "Computer Science",
            "Physics",
            "Mathematics",
            "Biology",
            "Chemistry",
            "Engineering",
            "Medicine",
            "Economics",
            "Psychology",
            "Statistics"
        ]
        
        # Try to load the model
        self.load_model()
    
    def load_model(self):
        """Load the trained model (SciBERT or simple model)"""
        try:
            # Try to load SciBERT model first
            scibert_path = os.getenv('MODEL_PATH', 'models/scibert_classifier')
            simple_path = 'models/simple_classifier'

            if os.path.exists(scibert_path) and os.path.exists(os.path.join(scibert_path, 'pytorch_model.bin')):
                self._load_scibert_model(scibert_path)
            elif os.path.exists(simple_path):
                self._load_simple_model(simple_path)
            else:
                self._load_base_model()

        except Exception as e:
            print(f"Error loading model: {e}")
            self.model_loaded = False

    def _load_scibert_model(self, model_path):
        """Load trained SciBERT model"""
        print(f"Loading SciBERT model from {model_path}")

        self.tokenizer = AutoTokenizer.from_pretrained(model_path)
        self.model = AutoModelForSequenceClassification.from_pretrained(model_path)

        # Load label encoder
        label_encoder_path = os.path.join(model_path, 'label_encoder.pkl')
        if os.path.exists(label_encoder_path):
            with open(label_encoder_path, 'rb') as f:
                self.label_encoder = pickle.load(f)
                self.discipline_labels = list(self.label_encoder.classes_)

        self.model.to(self.device)
        self.model.eval()
        self.model_loaded = True
        self.model_type = "scibert"
        print("SciBERT model loaded successfully")

    def _load_simple_model(self, model_path):
        """Load simple TF-IDF + Logistic Regression model"""
        print(f"Loading simple model from {model_path}")

        # Load vectorizer and classifier
        self.vectorizer = joblib.load(os.path.join(model_path, 'vectorizer.pkl'))
        self.classifier = joblib.load(os.path.join(model_path, 'classifier.pkl'))

        # Load label mapping
        with open(os.path.join(model_path, 'label_mapping.json'), 'r') as f:
            label_mapping = json.load(f)

        self.discipline_labels = list(label_mapping.keys())
        self.model_loaded = True
        self.model_type = "simple"
        print("Simple model loaded successfully")

    def _load_base_model(self):
        """Load base SciBERT model for development"""
        print("No trained model found, using keyword-based classification")

        # Use keyword-based classification as fallback
        self.discipline_labels = [
            "Biology", "Computer Science", "Economics", "Engineering",
            "Mathematics", "Physics", "Statistics"
        ]
        self.model_loaded = True
        self.model_type = "keyword_fallback"
        print("Keyword-based classification ready")
        self.model = AutoModelForSequenceClassification.from_pretrained(
            'allenai/scibert_scivocab_uncased',
            num_labels=len(self.discipline_labels)
        )
        self.model.to(self.device)
        self.model.eval()
        self.model_loaded = True
        self.model_type = "base"

        # Create a simple label encoder for development
        self.label_encoder = LabelEncoder()
        self.label_encoder.fit(self.discipline_labels)
    
    def preprocess_text(self, title: str, abstract: str) -> str:
        """Preprocess and combine title and abstract"""
        # Clean text
        title = re.sub(r'[^\w\s]', ' ', title.lower())
        abstract = re.sub(r'[^\w\s]', ' ', abstract.lower())
        
        # Remove extra whitespace
        title = ' '.join(title.split())
        abstract = ' '.join(abstract.split())
        
        # Combine title and abstract with special token
        combined_text = f"{title} [SEP] {abstract}"
        
        return combined_text
    
    async def predict(self, title: str, abstract: str, top_k: int = 3) -> Dict:
        """Make prediction for a paper"""
        if not self.model_loaded:
            raise Exception("Model not loaded")

        try:
            # Preprocess text
            text = self.preprocess_text(title, abstract)

            if hasattr(self, 'model_type') and self.model_type == "simple":
                return await self._predict_simple(text, top_k)
            elif hasattr(self, 'model_type') and self.model_type == "keyword_fallback":
                return await self._predict_keyword(text, top_k)
            else:
                return await self._predict_scibert(text, top_k)

        except Exception as e:
            raise Exception(f"Prediction error: {str(e)}")

    async def _predict_simple(self, text: str, top_k: int = 3) -> Dict:
        """Make prediction using simple model"""
        # Vectorize text
        text_tfidf = self.vectorizer.transform([text])

        # Get prediction probabilities
        probabilities = self.classifier.predict_proba(text_tfidf)[0]

        # Get top predictions
        top_indices = np.argsort(probabilities)[::-1][:top_k]
        top_probs = probabilities[top_indices]

        # Get class names
        classes = self.classifier.classes_
        predictions = [classes[idx] for idx in top_indices]

        # Extract key features
        features = self.extract_features(text)

        return {
            "predictions": predictions,
            "confidence_scores": top_probs.tolist(),
            "features": features,
            "model_type": "simple"
        }

    async def _predict_keyword(self, text: str, top_k: int = 3) -> Dict:
        """Make prediction using keyword-based classification"""
        text_lower = text.lower()

        # Improved keyword matching for different disciplines
        discipline_keywords = {
            'Biology': ['biology', 'cell', 'gene', 'protein', 'organism', 'species', 'evolution', 'dna', 'rna', 'molecular'],
            'Physics': ['physics', 'quantum', 'particle', 'energy', 'force', 'wave', 'field', 'matter', 'relativity', 'mechanics'],
            'Mathematics': ['mathematics', 'theorem', 'proof', 'equation', 'formula', 'algebra', 'calculus', 'geometry', 'topology', 'analysis'],
            'Computer Science': ['computer', 'algorithm', 'software', 'programming', 'ai', 'machine learning', 'neural', 'data', 'computing', 'artificial'],
            'Engineering': ['engineering', 'design', 'system', 'control', 'optimization', 'mechanical', 'electrical', 'civil', 'chemical', 'industrial'],
            'Economics': ['economics', 'market', 'price', 'trade', 'finance', 'economic', 'monetary', 'fiscal', 'investment', 'business'],
            'Statistics': ['statistics', 'statistical', 'probability', 'distribution', 'regression', 'correlation', 'hypothesis', 'sampling', 'variance', 'bayesian']
        }

        # Calculate scores for each discipline
        scores = {}
        for discipline, keywords in discipline_keywords.items():
            score = sum(1 for keyword in keywords if keyword in text_lower)
            scores[discipline] = score

        # Find the discipline with the highest score
        if max(scores.values()) > 0:
            predicted_discipline = max(scores, key=scores.get)
            confidence = min(0.95, 0.6 + (scores[predicted_discipline] * 0.05))  # Cap at 95%
        else:
            predicted_discipline = "Computer Science"  # Default
            confidence = 0.5

        # Create all predictions (normalized)
        total_score = sum(scores.values()) or 1
        all_predictions = {discipline: max(0.01, score/total_score) for discipline, score in scores.items()}
        all_predictions[predicted_discipline] = confidence

        # Normalize to sum to 1
        total = sum(all_predictions.values())
        all_predictions = {k: v/total for k, v in all_predictions.items()}

        # Get top predictions
        sorted_predictions = sorted(all_predictions.items(), key=lambda x: x[1], reverse=True)[:top_k]
        predictions = [pred[0] for pred in sorted_predictions]
        confidence_scores = [pred[1] for pred in sorted_predictions]

        # Extract key features
        features = self.extract_features(text)

        return {
            "predictions": predictions,
            "confidence_scores": confidence_scores,
            "features": features,
            "model_type": "keyword_fallback"
        }

    async def _predict_scibert(self, text: str, top_k: int = 3) -> Dict:
        """Make prediction using SciBERT model"""
        # Tokenize
        inputs = self.tokenizer(
            text,
            max_length=self.max_length,
            padding=True,
            truncation=True,
            return_tensors="pt"
        )

        # Move to device
        inputs = {k: v.to(self.device) for k, v in inputs.items()}

        # Make prediction
        with torch.no_grad():
            outputs = self.model(**inputs)
            logits = outputs.logits
            probabilities = torch.softmax(logits, dim=-1)

        # Get top predictions
        top_probs, top_indices = torch.topk(probabilities, top_k, dim=-1)

        # Convert to lists
        top_probs = top_probs.cpu().numpy().flatten()
        top_indices = top_indices.cpu().numpy().flatten()

        # Get label names
        if self.label_encoder:
            predictions = [self.label_encoder.inverse_transform([idx])[0] for idx in top_indices]
        else:
            predictions = [self.discipline_labels[idx] for idx in top_indices]

        # Extract key features
        features = self.extract_features(text)

        return {
            "predictions": predictions,
            "confidence_scores": top_probs.tolist(),
            "features": features,
            "model_type": "scibert"
        }
    
    def extract_features(self, text: str, max_features: int = 10) -> List[str]:
        """Extract key features/keywords from text"""
        # Simple keyword extraction (can be improved with TF-IDF or other methods)
        words = text.lower().split()
        
        # Remove common stop words
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'is', 'are', 'was', 'were', 'be', 'been', 'being', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could', 'should', 'may', 'might', 'must', 'can', 'this', 'that', 'these', 'those', 'sep'}
        
        # Filter words
        keywords = [word for word in words if len(word) > 3 and word not in stop_words]
        
        # Count frequency
        word_freq = {}
        for word in keywords:
            word_freq[word] = word_freq.get(word, 0) + 1
        
        # Sort by frequency and return top features
        sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
        
        return [word for word, freq in sorted_words[:max_features]]
    
    def is_model_loaded(self) -> bool:
        """Check if model is loaded"""
        return self.model_loaded
    
    def get_supported_labels(self) -> List[str]:
        """Get list of supported discipline labels"""
        return self.discipline_labels
