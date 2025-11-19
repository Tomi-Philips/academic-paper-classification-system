#!/usr/bin/env python3
"""
Flask Server with Dynamic History
Simple, reliable, and guaranteed to work
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import uuid
from datetime import datetime
import re
import io

# Try to import PyPDF2, but continue without it if not available
try:
    import PyPDF2
    PDF_SUPPORT = True
    print("PDF support enabled")
except ImportError:
    PDF_SUPPORT = False
    print("Warning: PyPDF2 not found. PDF upload will be disabled.")
    print("To enable PDF support, run: pip install PyPDF2")

# Create Flask app
app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# In-memory storage
submissions_store = []

def extract_text_from_pdf(file_data):
    """Extract text from PDF file"""
    if not PDF_SUPPORT:
        return "PDF Document", "PDF support not available. Please install PyPDF2: pip install PyPDF2"

    try:
        pdf_file = io.BytesIO(file_data)
        pdf_reader = PyPDF2.PdfReader(pdf_file)

        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() + " "

        # Try to extract title (first line or first sentence)
        lines = text.strip().split('\n')
        title = lines[0] if lines else "Untitled Paper"

        # Clean title
        title = re.sub(r'[^\w\s-]', '', title).strip()
        if len(title) > 100:
            title = title[:100] + "..."

        # Use full text as abstract for classification
        abstract = text.strip()

        return title, abstract

    except Exception as e:
        print(f"PDF extraction error: {e}")
        return "PDF Document", "Unable to extract text from PDF"

def predict_paper(title, abstract):
    """Enhanced keyword-based prediction with better balance"""
    text = f"{title} {abstract}".lower()

    # Enhanced keyword matching with scoring
    discipline_keywords = {
        'Computer Science': {
            'primary': ['computer', 'algorithm', 'software', 'programming', 'ai', 'artificial intelligence', 'machine learning', 'neural network', 'deep learning', 'data mining', 'database', 'computing'],
            'secondary': ['network', 'system', 'digital', 'technology', 'automation', 'computational', 'cyber', 'internet']
        },
        'Physics': {
            'primary': ['physics', 'quantum', 'particle', 'energy', 'force', 'wave', 'electromagnetic', 'relativity', 'mechanics', 'thermodynamics', 'optics'],
            'secondary': ['field', 'matter', 'radiation', 'atomic', 'nuclear', 'photon', 'electron']
        },
        'Biology': {
            'primary': ['biology', 'cell', 'gene', 'protein', 'organism', 'species', 'evolution', 'dna', 'rna', 'molecular', 'cellular', 'genetic'],
            'secondary': ['life', 'living', 'tissue', 'organ', 'ecosystem', 'biodiversity', 'mutation']
        },
        'Mathematics': {
            'primary': ['mathematics', 'theorem', 'proof', 'equation', 'formula', 'algebra', 'calculus', 'geometry', 'topology', 'analysis', 'mathematical'],
            'secondary': ['function', 'variable', 'derivative', 'integral', 'matrix', 'vector', 'number']
        },
        'Engineering': {
            'primary': ['engineering', 'design', 'construction', 'mechanical', 'electrical', 'civil', 'chemical', 'industrial', 'structural'],
            'secondary': ['system', 'control', 'optimization', 'manufacturing', 'technical', 'process']
        },
        'Economics': {
            'primary': ['economics', 'economic', 'market', 'finance', 'financial', 'trade', 'business', 'investment', 'monetary', 'fiscal'],
            'secondary': ['price', 'cost', 'profit', 'revenue', 'banking', 'currency', 'commerce']
        },
        'Statistics': {
            'primary': ['statistics', 'statistical', 'probability', 'distribution', 'regression', 'correlation', 'hypothesis', 'sampling', 'variance', 'bayesian'],
            'secondary': ['data', 'analysis', 'model', 'test', 'significance', 'confidence']
        }
    }

    # Calculate weighted scores for each discipline
    scores = {}
    for discipline, keywords in discipline_keywords.items():
        primary_score = sum(3 for keyword in keywords['primary'] if keyword in text)
        secondary_score = sum(1 for keyword in keywords['secondary'] if keyword in text)
        scores[discipline] = primary_score + secondary_score

    # Find the discipline with the highest score
    if max(scores.values()) > 0:
        predicted_discipline = max(scores, key=scores.get)
        max_score = scores[predicted_discipline]

        # Calculate confidence based on score and relative difference
        total_score = sum(scores.values())
        confidence = min(0.95, 0.5 + (max_score / max(total_score, 1)) * 0.4)

        # Boost confidence if there's a clear winner
        sorted_scores = sorted(scores.values(), reverse=True)
        if len(sorted_scores) > 1 and sorted_scores[0] > sorted_scores[1] * 2:
            confidence = min(0.95, confidence + 0.1)

    else:
        # No keywords found - make a more balanced guess
        predicted_discipline = "Mathematics"  # Changed from Computer Science
        confidence = 0.3
        # Set equal scores for all disciplines when no keywords found
        scores = {discipline: 1 for discipline in discipline_keywords.keys()}

    # Find actual keywords detected in the text
    detected_keywords = []
    for discipline, keywords in discipline_keywords.items():
        for keyword_type in ['primary', 'secondary']:
            for keyword in keywords[keyword_type]:
                if keyword in text:
                    detected_keywords.append(keyword)

    # Remove duplicates and sort
    detected_keywords = sorted(list(set(detected_keywords)))

    # Calculate percentages for ALL disciplines
    total_score = sum(scores.values()) or len(scores)

    # Create percentage distribution
    all_predictions = {}
    for discipline, score in scores.items():
        if discipline == predicted_discipline:
            # Main prediction gets the calculated confidence
            all_predictions[discipline] = confidence
        else:
            # Other disciplines get proportional scores
            base_percentage = (score / total_score) * (1 - confidence)
            # Ensure minimum 1% for each discipline
            all_predictions[discipline] = max(0.01, base_percentage)

    # Normalize to ensure total is 100%
    total_percentage = sum(all_predictions.values())
    if total_percentage > 0:
        all_predictions = {k: v / total_percentage for k, v in all_predictions.items()}

    # Ensure all disciplines are represented with at least 1%
    for discipline in discipline_keywords.keys():
        if discipline not in all_predictions:
            all_predictions[discipline] = 0.01

    # Final normalization
    total_percentage = sum(all_predictions.values())
    all_predictions = {k: v / total_percentage for k, v in all_predictions.items()}

    return predicted_discipline, confidence, all_predictions, detected_keywords

@app.route('/')
def root():
    return jsonify({
        "message": "Academic Paper Classification API with Dynamic History",
        "status": "running",
        "total_submissions": len(submissions_store),
        "version": "2.0.0"
    })

@app.route('/api/health')
def health_check():
    return jsonify({
        "status": "healthy",
        "message": "Flask API with Dynamic History",
        "total_submissions": len(submissions_store),
        "version": "2.0.0"
    })

@app.route('/api/predict', methods=['POST'])
def predict():
    try:
        # Check if it's a file upload or JSON data
        if 'file' in request.files:
            # Handle PDF upload
            file = request.files['file']
            if file.filename == '':
                return jsonify({'error': 'No file selected'}), 400

            if not file.filename.lower().endswith('.pdf'):
                return jsonify({'error': 'Only PDF files are supported'}), 400

            if not PDF_SUPPORT:
                return jsonify({'error': 'PDF support not available. Please run: pip install PyPDF2'}), 400

            # Extract text from PDF
            file_data = file.read()
            title, abstract = extract_text_from_pdf(file_data)

            print(f"PDF uploaded: {file.filename}")
            print(f"Extracted title: {title[:50]}...")
            print(f"Extracted text length: {len(abstract)} characters")

        else:
            # Handle JSON data
            data = request.get_json()
            if not data:
                return jsonify({'error': 'No data provided'}), 400

            title = data.get('title', '')
            abstract = data.get('abstract', '')

            if not title and not abstract:
                return jsonify({'error': 'Title or abstract required'}), 400
        
        # Make prediction
        predicted_discipline, confidence, all_predictions, detected_keywords = predict_paper(title, abstract)
        
        # Create submission record
        submission_id = str(uuid.uuid4())
        submission = {
            'submission_id': submission_id,
            'title': title,
            'abstract': abstract,
            'predicted_discipline': predicted_discipline,
            'confidence': confidence,
            'all_predictions': all_predictions,
            'top_features': detected_keywords[:10] if detected_keywords else ['no specific keywords detected'],
            'model_used': 'enhanced_keywords',
            'submitted_at': datetime.now().isoformat(),
            'feedback_given': False
        }
        
        # Store submission
        submissions_store.append(submission)
        
        # Keep only last 1000 submissions
        if len(submissions_store) > 1000:
            submissions_store[:] = submissions_store[-1000:]
        
        print(f"Prediction: {title[:30]}... -> {predicted_discipline} ({confidence:.1%})")
        
        return jsonify({
            'submission_id': submission_id,
            'predicted_discipline': predicted_discipline,
            'confidence': confidence,
            'all_predictions': all_predictions,
            'top_features': detected_keywords[:10] if detected_keywords else ['no specific keywords detected'],
            'model_used': 'enhanced_keywords'
        })
        
    except Exception as e:
        print(f"Prediction error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/history')
def get_history():
    try:
        limit = int(request.args.get('limit', 50))
        
        # Return recent submissions (most recent first)
        recent_submissions = submissions_store[-limit:] if submissions_store else []
        recent_submissions.reverse()  # Most recent first
        
        return jsonify({
            "history": recent_submissions,
            "total": len(recent_submissions)
        })
        
    except Exception as e:
        print(f"History error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/results/<submission_id>')
def get_results(submission_id):
    """Get results for a specific submission ID"""
    try:
        # Find submission by ID
        for submission in submissions_store:
            if submission['submission_id'] == submission_id:
                return jsonify(submission)

        # If not found, return 404
        return jsonify({'error': 'Submission not found'}), 404

    except Exception as e:
        print(f"Results error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/labels')
def get_labels():
    return jsonify({
        "labels": [
            "Biology", "Computer Science", "Economics", "Engineering",
            "Mathematics", "Physics", "Statistics"
        ]
    })

if __name__ == "__main__":
    print("FLASK API SERVER WITH DYNAMIC HISTORY")
    print("=" * 50)
    print("URL: http://localhost:8000")
    print("Health: http://localhost:8000/api/health")
    print("History: http://localhost:8000/api/history")
    print("=" * 50)
    
    app.run(host='localhost', port=8000, debug=False)
