#Agentic Resume updater
import os
import re
import json
from typing import Dict, List, Optional, Tuple
import openai
from docx import Document
import PyPDF2
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
import streamlit as st
import pandas as pd
import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

load_dotenv()

class ResumeOptimizer:
    def __init__(self, api_key: str):
        """Initialize the Resume Optimizer with OpenAI API key."""
        self.client = openai.OpenAI(api_key=api_key)
        self.stop_words = set(stopwords.words('english'))
        
    def extract_text_from_pdf(self, file_path: str) -> str:
        """Extract text from PDF file."""
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                text = ""
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
                return text.strip()
        except Exception as e:
            raise Exception(f"Error reading PDF: {str(e)}")
    
    def extract_text_from_docx(self, file_path: str) -> str:
        """Extract text from DOCX file."""
        try:
            doc = Document(file_path)
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text.strip()
        except Exception as e:
            raise Exception(f"Error reading DOCX: {str(e)}")
    
    def extract_text_from_file(self, file_path: str) -> str:
        """Extract text from various file formats."""
        file_extension = file_path.lower().split('.')[-1]
        
        if file_extension == 'pdf':
            return self.extract_text_from_pdf(file_path)
        elif file_extension in ['docx', 'doc']:
            return self.extract_text_from_docx(file_path)
        elif file_extension == 'txt':
            with open(file_path, 'r', encoding='utf-8') as file:
                return file.read()
        else:
            raise ValueError(f"Unsupported file format: {file_extension}")
    
    def extract_job_description(self, url: str) -> str:
        """Extract job description from URL."""
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            response = requests.get(url, headers=headers)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove script and style elements
            for script in soup(["script", "style"]):
                script.decompose()
            
            # Try to find job description in common containers
            job_desc_selectors = [
                'div[class*="job-description"]',
                'div[class*="description"]',
                'div[class*="content"]',
                'div[class*="details"]',
                'section[class*="description"]',
                'article[class*="job"]',
                '.job-content',
                '.job-details',
                '.description-content'
            ]
            
            job_description = ""
            for selector in job_desc_selectors:
                elements = soup.select(selector)
                if elements:
                    job_description = " ".join([elem.get_text() for elem in elements])
                    break
            
            if not job_description:
                # Fallback to getting all text
                job_description = soup.get_text()
            
            # Clean up the text
            job_description = re.sub(r'\s+', ' ', job_description).strip()
            return job_description
            
        except Exception as e:
            raise Exception(f"Error extracting job description from URL: {str(e)}")
    
    def analyze_resume_and_job(self, resume_text: str, job_description: str) -> Dict:
        """Analyze resume against job description using OpenAI."""
        try:
            prompt = f"""
            You are an expert resume optimization specialist. Analyze the following resume and job description, then provide detailed recommendations for improvement.

            RESUME:
            {resume_text}

            JOB DESCRIPTION:
            {job_description}

            Please provide a comprehensive analysis in the following JSON format:
            {{
                "match_score": 0-100,
                "strengths": ["list of strengths that match the job"],
                "gaps": ["list of missing skills or experiences"],
                "keyword_matches": ["keywords from job description found in resume"],
                "missing_keywords": ["important keywords from job description not in resume"],
                "recommendations": [
                    {{
                        "section": "section name (e.g., 'Summary', 'Experience', 'Skills')",
                        "current": "current content",
                        "suggested": "improved content",
                        "reason": "why this change is needed"
                    }}
                ],
                "optimized_summary": "A new professional summary tailored to this job",
                "optimized_skills": ["list of skills to highlight/add"],
                "action_verbs": ["powerful action verbs to use in experience descriptions"]
            }}
            """
            
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are an expert resume optimization specialist with 10+ years of experience helping professionals land their dream jobs."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=3000
            )
            
            analysis_text = response.choices[0].message.content
            
            # Try to extract JSON from the response
            try:
                # Look for JSON in the response
                json_match = re.search(r'\{.*\}', analysis_text, re.DOTALL)
                if json_match:
                    analysis = json.loads(json_match.group())
                else:
                    # Fallback: create a structured response
                    analysis = {
                        "match_score": 75,
                        "strengths": ["Strong technical background"],
                        "gaps": ["Missing specific industry experience"],
                        "keyword_matches": [],
                        "missing_keywords": [],
                        "recommendations": [],
                        "optimized_summary": "Experienced professional with strong technical skills",
                        "optimized_skills": [],
                        "action_verbs": ["Developed", "Implemented", "Led", "Managed"]
                    }
            except json.JSONDecodeError:
                # Create a fallback analysis
                analysis = {
                    "match_score": 75,
                    "strengths": ["Strong technical background"],
                    "gaps": ["Missing specific industry experience"],
                    "keyword_matches": [],
                    "missing_keywords": [],
                    "recommendations": [],
                    "optimized_summary": "Experienced professional with strong technical skills",
                    "optimized_skills": [],
                    "action_verbs": ["Developed", "Implemented", "Led", "Managed"]
                }
            
            return analysis
            
        except Exception as e:
            raise Exception(f"Error analyzing resume and job description: {str(e)}")
    
    def generate_optimized_resume(self, resume_text: str, job_description: str, analysis: Dict) -> str:
        """Generate an optimized resume based on the analysis."""
        try:
            prompt = f"""
            Based on the analysis provided, generate an optimized version of the resume that better matches the job description.

            ORIGINAL RESUME:
            {resume_text}

            JOB DESCRIPTION:
            {job_description}

            ANALYSIS:
            {json.dumps(analysis, indent=2)}

            Please generate a complete, optimized resume that:
            1. Incorporates the recommended changes
            2. Uses the suggested keywords and action verbs
            3. Highlights relevant experience and skills
            4. Maintains professional formatting
            5. Is tailored specifically to this job posting

            Return the optimized resume as plain text with clear section headers.
            """
            
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are an expert resume writer who creates compelling, ATS-friendly resumes that get results."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=4000
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            raise Exception(f"Error generating optimized resume: {str(e)}")
    
    def optimize_resume(self, resume_file_path: str, job_url: str) -> Tuple[Dict, str]:
        """Main method to optimize a resume based on a job description."""
        try:
            # Extract resume text
            resume_text = self.extract_text_from_file(resume_file_path)
            
            # Extract job description
            job_description = self.extract_job_description(job_url)
            
            # Analyze resume against job description
            analysis = self.analyze_resume_and_job(resume_text, job_description)
            
            # Generate optimized resume
            optimized_resume = self.generate_optimized_resume(resume_text, job_description, analysis)
            
            return analysis, optimized_resume
            
        except Exception as e:
            raise Exception(f"Error optimizing resume: {str(e)}")

def main():
    """Main function for command line usage."""
    import argparse
    
    parser = argparse.ArgumentParser(description='Optimize resume based on job description')
    parser.add_argument('--resume', required=True, help='Path to resume file (PDF, DOCX, or TXT)')
    parser.add_argument('--job-url', required=True, help='URL of job description')
    parser.add_argument('--api-key', help='OpenAI API key (or set OPENAI_API_KEY env var)')
    parser.add_argument('--output', default='optimized_resume.txt', help='Output file for optimized resume')
    
    args = parser.parse_args()

    #load dot env file
    load_dotenv()
    
    # Get API key
    api_key = args.api_key or os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("Error: OpenAI API key is required. Set OPENAI_API_KEY environment variable or use --api-key")
        return
    
    try:
        optimizer = ResumeOptimizer(api_key)
        analysis, optimized_resume = optimizer.optimize_resume(args.resume, args.job_url)
        
        # Save optimized resume
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(optimized_resume)
        
        print(f"Resume optimization complete!")
        print(f"Match Score: {analysis.get('match_score', 'N/A')}%")
        print(f"Optimized resume saved to: {args.output}")
        
        # Print analysis summary
        print("\n=== ANALYSIS SUMMARY ===")
        print(f"Strengths: {', '.join(analysis.get('strengths', []))}")
        print(f"Gaps: {', '.join(analysis.get('gaps', []))}")
        print(f"Missing Keywords: {', '.join(analysis.get('missing_keywords', []))}")
        
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    main()
