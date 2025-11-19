import fitz  # PyMuPDF
from fastapi import UploadFile
import re
from typing import Dict, Optional
import io

class PDFService:
    def __init__(self):
        self.max_file_size = 10 * 1024 * 1024  # 10MB
    
    async def extract_text_from_pdf(self, file: UploadFile) -> Dict[str, str]:
        """Extract title and abstract from PDF file"""
        try:
            # Check file size
            content = await file.read()
            if len(content) > self.max_file_size:
                raise Exception("File size too large. Maximum size is 10MB.")
            
            # Check file type
            if not file.filename.lower().endswith('.pdf'):
                raise Exception("Only PDF files are supported.")
            
            # Open PDF
            pdf_document = fitz.open(stream=content, filetype="pdf")
            
            # Extract text from first few pages (title and abstract usually on first page)
            full_text = ""
            max_pages = min(3, pdf_document.page_count)  # Check first 3 pages
            
            for page_num in range(max_pages):
                page = pdf_document.get_page(page_num)
                full_text += page.get_text()
            
            pdf_document.close()
            
            # Extract title and abstract
            extracted_data = self.parse_academic_paper(full_text)
            
            return extracted_data
            
        except Exception as e:
            raise Exception(f"PDF processing error: {str(e)}")
    
    def parse_academic_paper(self, text: str) -> Dict[str, str]:
        """Parse academic paper text to extract title and abstract"""
        lines = text.split('\n')
        lines = [line.strip() for line in lines if line.strip()]
        
        title = ""
        abstract = ""
        
        # Try to find title (usually the first substantial line)
        title_found = False
        for i, line in enumerate(lines):
            if len(line) > 10 and not title_found:
                # Skip common headers
                if not any(header in line.lower() for header in ['page', 'doi:', 'arxiv:', 'journal', 'conference']):
                    title = line
                    title_found = True
                    break
        
        # Try to find abstract
        abstract_patterns = [
            r'abstract[:\s]+(.*?)(?=\n\s*(?:keywords|introduction|1\.|i\.|background))',
            r'abstract[:\s]+(.*?)(?=\n\s*[A-Z][a-z]+:)',
            r'abstract[:\s]+(.*?)(?=\n\s*\d+\.)',
        ]
        
        text_lower = text.lower()
        for pattern in abstract_patterns:
            match = re.search(pattern, text_lower, re.DOTALL | re.IGNORECASE)
            if match:
                abstract = match.group(1).strip()
                # Clean up the abstract
                abstract = re.sub(r'\s+', ' ', abstract)
                abstract = re.sub(r'\n+', ' ', abstract)
                break
        
        # If no abstract found with patterns, try to find it by keyword
        if not abstract:
            abstract_start = -1
            for i, line in enumerate(lines):
                if 'abstract' in line.lower() and len(line) < 50:
                    abstract_start = i + 1
                    break
            
            if abstract_start != -1:
                # Collect lines until we hit a section header or keywords
                abstract_lines = []
                for i in range(abstract_start, min(abstract_start + 20, len(lines))):
                    line = lines[i]
                    if any(keyword in line.lower() for keyword in ['keywords', 'introduction', '1.', 'i.', 'background']):
                        break
                    if len(line) > 5:  # Skip very short lines
                        abstract_lines.append(line)
                
                abstract = ' '.join(abstract_lines)
        
        # Clean up extracted text
        title = self.clean_text(title)
        abstract = self.clean_text(abstract)
        
        # Validate extracted content
        if len(title) < 10:
            title = "Title not found"
        if len(abstract) < 50:
            abstract = "Abstract not found or too short"
        
        return {
            "title": title[:500],  # Limit title length
            "abstract": abstract[:5000]  # Limit abstract length
        }
    
    def clean_text(self, text: str) -> str:
        """Clean extracted text"""
        if not text:
            return ""
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove special characters but keep basic punctuation
        text = re.sub(r'[^\w\s\.\,\;\:\!\?\-\(\)]', ' ', text)
        
        # Remove multiple spaces
        text = re.sub(r'\s+', ' ', text)
        
        return text.strip()
    
    def validate_pdf_content(self, title: str, abstract: str) -> bool:
        """Validate that extracted content is meaningful"""
        # Check if title and abstract have reasonable content
        if len(title) < 10 or len(abstract) < 50:
            return False
        
        # Check if content is not just repeated characters or numbers
        if len(set(title.replace(' ', ''))) < 5:
            return False
        
        if len(set(abstract.replace(' ', ''))) < 10:
            return False
        
        return True
