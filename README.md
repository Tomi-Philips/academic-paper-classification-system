# Academic Paper Classification System

A deep learning-based web application that automatically classifies academic research papers into predefined disciplines using SciBERT and provides a user-friendly interface for researchers and institutions.

## 🚀 Features

### Core Functionality

- **AI-Powered Classification**: Uses fine-tuned SciBERT model for accurate discipline prediction
- **Multiple Input Methods**: Submit papers via text input (title + abstract) or PDF upload
- **Real-time Predictions**: Get instant classification results with confidence scores
- **Detailed Analytics**: View key features extracted from papers and prediction confidence

### User Management

- **Firebase Authentication**: Secure user registration and login
- **Submission History**: Track all previous submissions and results
- **Feedback System**: Users can provide corrections to improve model accuracy
- **Admin Dashboard**: Monitor system performance and user activity

### Technical Features

- **Responsive Design**: Works seamlessly on desktop and mobile devices
- **PDF Processing**: Automatic text extraction from uploaded PDF files
- **RESTful API**: Clean API design for easy integration
- **Real-time Updates**: Live dashboard updates and notifications

## 🏗️ Architecture

### Frontend (React + Tailwind CSS)

- **Framework**: React 19 with Vite
- **Styling**: Tailwind CSS with custom design system
- **Routing**: React Router for navigation
- **State Management**: React Context for authentication
- **UI Components**: Headless UI and Heroicons

### Backend (Python + FastAPI)

- **Framework**: FastAPI for high-performance API
- **ML Model**: SciBERT (allenai/scibert_scivocab_uncased)
- **PDF Processing**: PyMuPDF for text extraction
- **Authentication**: Firebase Admin SDK
- **Database**: Firebase Firestore

### Machine Learning

- **Base Model**: SciBERT pre-trained on scientific literature
- **Fine-tuning**: Custom classification head for discipline prediction
- **Preprocessing**: Text cleaning, tokenization, and feature extraction
- **Evaluation**: Accuracy, F1-score, precision, and recall metrics

## 📋 Prerequisites

### System Requirements

- Node.js 18+ and npm
- Python 3.8+
- Git

### External Services

- Firebase project with Authentication and Firestore enabled
- (Optional) Cloudinary account for image processing

## 🛠️ Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd academic-research-papers
```

### 2. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your configuration
```

### 3. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Set up environment variables
cp .env.example .env
# Edit .env with your Firebase configuration
```

### 4. Firebase Configuration

1. Create a Firebase project at https://console.firebase.google.com
2. Enable Authentication and Firestore
3. Download service account key and place in backend directory
4. Update environment variables with your Firebase configuration

## 🚀 Running the Application

### 🎯 **FIRST TIME SETUP (New System)**

If you copied this project to a new computer, run setup first:

#### **AUTOMATIC SETUP (RECOMMENDED)**
```bash
# Double-click this file to install all dependencies:
SETUP.bat

# OR run:
python SETUP.py
```

### 🎯 **RUNNING THE APPLICATION**

#### **EASIEST METHOD: Double-click START.bat**
Just double-click the `START.bat` file in Windows Explorer

#### **Alternative: Command Line**
```bash
# Windows Batch File (RECOMMENDED)
START.bat

# OR Python Script
python START.py
```

**What happens automatically:**
1. ✅ Backend server starts (Flask with dynamic history)
2. ✅ Frontend server starts (React with Vite)
3. ✅ Browser opens to http://localhost:5173
4. ✅ System ready to use!

### 🌐 Access Your Application
- **Main App**: http://localhost:5173
- **Dynamic History**: http://localhost:5173/history
- **Backend API**: http://localhost:8000
- **API Health**: http://localhost:8000/api/health

## ✅ Features Working

### 🎯 **Classification System**
- **Balanced Classification**: No more "always Computer Science"
- **7 Disciplines**: Biology, Computer Science, Economics, Engineering, Mathematics, Physics, Statistics
- **PDF Support**: Upload PDFs with automatic text extraction
- **Enhanced Accuracy**: Improved keyword detection and confidence scoring

### 📊 **Dynamic History**
- **Real-time Storage**: All submissions automatically saved
- **Complete History**: View all past classifications
- **Direct URLs**: Access results via direct links
- **No Static Data**: Everything is dynamic and real

### 🔧 Manual Startup (If Needed)

If you need to start servers manually:

#### Backend Server
```bash
cd backend
python flask_server.py
```

#### Frontend Server
```bash
cd frontend
npm run dev
```

### 🛑 Stopping the Servers
Simply close the two command windows that opened, or press Ctrl+C in each window.

### Production Mode

#### Backend

```bash
cd backend
uvicorn main:app --host 0.0.0.0 --port 8000
```

#### Frontend

```bash
cd frontend
npm run build
npm run preview
```

## 📊 Dataset & Model Performance

The system uses the arXiv academic papers dataset with:

- **53,474 total papers** processed
- **45,703 training samples** across 7 disciplines
- **Preprocessed and cleaned** text data with discipline mapping

### Supported Disciplines (Current Model)

- **Computer Science** (87% precision, 79% recall)
- **Physics** (94% precision, 87% recall)
- **Mathematics** (90% precision, 89% recall)
- **Biology** (81% precision, 90% recall)
- **Statistics** (65% precision, 58% recall)
- **Economics** (75% precision, 67% recall)
- **Engineering** (68% precision, 56% recall)

### Model Performance

- **Overall Accuracy**: 84.85%
- **Weighted F1-Score**: 85%
- **Model Type**: TF-IDF + Logistic Regression (deployed)
- **Advanced Model**: SciBERT fine-tuned (available for training)

## 🧪 Model Training

### Data Preprocessing

1. Text cleaning and normalization
2. Tokenization using SciBERT tokenizer
3. Sequence truncation/padding to 512 tokens
4. Label encoding for classification

### Training Process

1. Load pre-trained SciBERT model
2. Add classification head for discipline prediction
3. Fine-tune on academic paper dataset
4. Evaluate using cross-validation
5. Save best performing model

### Evaluation Metrics

- **Accuracy**: Overall classification accuracy
- **Macro F1-Score**: Average F1-score across all classes
- **Per-class Metrics**: Precision, recall, and F1 for each discipline

## 📡 API Documentation

### Authentication

All protected endpoints require Firebase ID token in Authorization header:

```
Authorization: Bearer <firebase-id-token>
```

### Endpoints

#### POST /api/predict

Classify a paper from text or PDF

```json
{
  "title": "Paper title",
  "abstract": "Paper abstract"
}
```

#### POST /api/feedback

Submit user feedback

```json
{
  "submission_id": "uuid",
  "correct_label": "Computer Science",
  "feedback_text": "Optional feedback"
}
```

#### GET /api/history

Get user submission history

```json
{
  "limit": 50
}
```

#### GET /api/labels

Get supported discipline labels

## 🔧 Configuration

### Environment Variables

#### Backend (.env)

```env
FIREBASE_CREDENTIALS_PATH=firebase-credentials.json
MODEL_PATH=models/scibert_classifier
API_HOST=0.0.0.0
API_PORT=8000
```

#### Frontend (.env)

```env
VITE_FIREBASE_API_KEY=your_api_key
VITE_FIREBASE_AUTH_DOMAIN=your_domain
VITE_FIREBASE_PROJECT_ID=your_project_id
VITE_API_BASE_URL=http://localhost:8000
```

## 🧪 Testing

### Backend Tests

```bash
cd backend
pytest tests/
```

### Frontend Tests

```bash
cd frontend
npm test
```

## 📈 Performance Optimization

### Model Optimization

- Model quantization for faster inference
- Batch processing for multiple predictions
- Caching for frequently accessed data

### Frontend Optimization

- Code splitting and lazy loading
- Image optimization and compression
- Service worker for offline functionality

## 🚀 Deployment

### Docker Deployment

```bash
# Build and run with Docker Compose
docker-compose up --build
```

### Cloud Deployment

- **Frontend**: Deploy to Vercel, Netlify, or Firebase Hosting
- **Backend**: Deploy to Google Cloud Run, AWS Lambda, or Heroku
- **Database**: Use Firebase Firestore or MongoDB Atlas

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **SciBERT**: Allen Institute for AI
- **Firebase**: Google Cloud Platform
- **Tailwind CSS**: Tailwind Labs
- **React**: Meta (Facebook)
- **FastAPI**: Sebastián Ramirez

## 📞 Support

For support and questions:

- Create an issue on GitHub
- Contact the development team
- Check the documentation wiki

---

**Built with ❤️ for the academic research community**
