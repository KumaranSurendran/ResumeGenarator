#!/usr/bin/env python3
"""
Example usage of the Resume Optimizer AI
"""

import os
from resume_agent import ResumeOptimizer

def main():
    # Example usage
    api_key = os.getenv('OPENAI_API_KEY')
    
    if not api_key:
        print("Please set your OPENAI_API_KEY environment variable")
        print("You can get an API key from: https://platform.openai.com/api-keys")
        return
    
    # Initialize the optimizer
    optimizer = ResumeOptimizer(api_key)
    
    # Example: Optimize a resume
    try:
        # Replace with your actual file paths and job URL
        resume_path = "sample_resume.pdf"  # Your resume file
        job_url = "https://example.com/job-posting"  # Job description URL
        
        print("Starting resume optimization...")
        print(f"Resume: {resume_path}")
        print(f"Job URL: {job_url}")
        
        # Optimize the resume
        analysis, optimized_resume = optimizer.optimize_resume(resume_path, job_url)
        
        # Display results
        print("\n" + "="*50)
        print("OPTIMIZATION COMPLETE!")
        print("="*50)
        
        print(f"\nMatch Score: {analysis.get('match_score', 'N/A')}%")
        
        print(f"\nStrengths ({len(analysis.get('strengths', []))}):")
        for strength in analysis.get('strengths', []):
            print(f"  ✅ {strength}")
        
        print(f"\nAreas for Improvement ({len(analysis.get('gaps', []))}):")
        for gap in analysis.get('gaps', []):
            print(f"  ⚠️  {gap}")
        
        print(f"\nKeyword Matches ({len(analysis.get('keyword_matches', []))}):")
        for keyword in analysis.get('keyword_matches', []):
            print(f"  ✅ {keyword}")
        
        print(f"\nMissing Keywords ({len(analysis.get('missing_keywords', []))}):")
        for keyword in analysis.get('missing_keywords', []):
            print(f"  ❌ {keyword}")
        
        # Save optimized resume
        with open("optimized_resume.txt", "w", encoding="utf-8") as f:
            f.write(optimized_resume)
        
        print(f"\nOptimized resume saved to: optimized_resume.txt")
        
        # Show first few lines of optimized resume
        print("\n" + "="*50)
        print("OPTIMIZED RESUME PREVIEW:")
        print("="*50)
        lines = optimized_resume.split('\n')
        for line in lines[:20]:  # Show first 20 lines
            print(line)
        if len(lines) > 20:
            print("...")
            print(f"(Showing first 20 lines of {len(lines)} total lines)")
        
    except FileNotFoundError:
        print(f"Error: Resume file '{resume_path}' not found")
        print("Please make sure the file exists and the path is correct")
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    main()
