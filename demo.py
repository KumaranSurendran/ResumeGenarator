#!/usr/bin/env python3
"""
Demo script showing how to use the Resume Optimizer AI
"""

import os
import tempfile
from resume_agent import ResumeOptimizer

def demo_with_sample_resume():
    """Demo using the sample resume and a mock job description"""
    
    print("🚀 Resume Optimizer AI - Demo")
    print("=" * 50)
    
    # Check if API key is set
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("❌ Please set your OPENAI_API_KEY environment variable")
        print("   You can get an API key from: https://platform.openai.com/api-keys")
        print("   Then run: export OPENAI_API_KEY='your_key_here'")
        return
    
    print("✅ OpenAI API key found")
    
    # Create a temporary job description file for demo
    job_description = """
    Software Engineer - Full Stack Developer
    
    We are looking for a talented Software Engineer to join our team. The ideal candidate will have:
    
    Requirements:
    - 3+ years of experience in software development
    - Strong proficiency in Python, JavaScript, and React
    - Experience with cloud platforms (AWS, Azure, or GCP)
    - Knowledge of database design and optimization
    - Experience with microservices architecture
    - Strong problem-solving and communication skills
    - Experience with DevOps practices and CI/CD pipelines
    - Knowledge of containerization (Docker, Kubernetes)
    - Experience with Agile development methodologies
    
    Responsibilities:
    - Design and develop scalable web applications
    - Collaborate with cross-functional teams
    - Implement best practices for code quality and testing
    - Mentor junior developers
    - Participate in code reviews and technical discussions
    
    Nice to have:
    - Experience with machine learning frameworks
    - Knowledge of GraphQL
    - Experience with mobile development
    - Previous startup experience
    """
    
    # Save job description to a temporary file
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
        f.write(job_description)
        job_file = f.name
    
    try:
        # Initialize optimizer
        print("🔧 Initializing Resume Optimizer...")
        optimizer = ResumeOptimizer(api_key)
        
        # Use the sample resume
        resume_path = "sample_resume.txt"
        if not os.path.exists(resume_path):
            print(f"❌ Sample resume not found: {resume_path}")
            return
        
        print(f"📄 Using sample resume: {resume_path}")
        print(f"💼 Using demo job description")
        
        # Optimize resume
        print("\n🔄 Analyzing resume and job description...")
        print("   This may take a moment...")
        
        analysis, optimized_resume = optimizer.optimize_resume(resume_path, job_file)
        
        # Display results
        print("\n" + "=" * 50)
        print("📊 ANALYSIS RESULTS")
        print("=" * 50)
        
        print(f"\n🎯 Match Score: {analysis.get('match_score', 'N/A')}%")
        
        print(f"\n✅ Strengths ({len(analysis.get('strengths', []))}):")
        for i, strength in enumerate(analysis.get('strengths', []), 1):
            print(f"   {i}. {strength}")
        
        print(f"\n⚠️  Areas for Improvement ({len(analysis.get('gaps', []))}):")
        for i, gap in enumerate(analysis.get('gaps', []), 1):
            print(f"   {i}. {gap}")
        
        print(f"\n🔑 Keyword Matches ({len(analysis.get('keyword_matches', []))}):")
        for keyword in analysis.get('keyword_matches', []):
            print(f"   ✅ {keyword}")
        
        print(f"\n❌ Missing Keywords ({len(analysis.get('missing_keywords', []))}):")
        for keyword in analysis.get('missing_keywords', []):
            print(f"   ❌ {keyword}")
        
        # Save optimized resume
        output_file = "demo_optimized_resume.txt"
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(optimized_resume)
        
        print(f"\n💾 Optimized resume saved to: {output_file}")
        
        # Show preview of optimized resume
        print("\n" + "=" * 50)
        print("📄 OPTIMIZED RESUME PREVIEW")
        print("=" * 50)
        lines = optimized_resume.split('\n')
        for line in lines[:15]:  # Show first 15 lines
            print(line)
        if len(lines) > 15:
            print("...")
            print(f"(Showing first 15 lines of {len(lines)} total lines)")
        
        print("\n" + "=" * 50)
        print("✅ Demo completed successfully!")
        print("=" * 50)
        
    except Exception as e:
        print(f"❌ Error during demo: {str(e)}")
    finally:
        # Clean up temporary file
        if os.path.exists(job_file):
            os.unlink(job_file)

if __name__ == "__main__":
    demo_with_sample_resume()
