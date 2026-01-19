import streamlit as st
import os
import tempfile
from resume_agent import ResumeOptimizer
import json

# Page configuration
st.set_page_config(
    page_title="Resume Optimizer AI",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        margin-bottom: 2rem;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
    }
    .recommendation-card {
        background: #f8f9fa;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #667eea;
        margin: 0.5rem 0;
    }
    .strength-item {
        background: #d4edda;
        padding: 0.5rem;
        border-radius: 5px;
        margin: 0.25rem 0;
        border-left: 3px solid #28a745;
    }
    .gap-item {
        background: #f8d7da;
        padding: 0.5rem;
        border-radius: 5px;
        margin: 0.25rem 0;
        border-left: 3px solid #dc3545;
    }
    /* Hide the eye icon for password inputs */
    .stTextInput > div > div > div > button {
        display: none !important;
    }
    /* Alternative selector for newer Streamlit versions */
    [data-testid="stTextInput"] button[aria-label="Show password"] {
        display: none !important;
    }
    /* Hide the eye icon using more specific selectors */
    .stTextInput [data-testid="stTextInput"] button {
        display: none !important;
    }
    /* Target the password toggle button specifically */
    .stTextInput button[aria-label*="password"] {
        display: none !important;
    }
    /* Hide any button within password input containers */
    div[data-testid="stTextInput"] button {
        display: none !important;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Header
    st.markdown('<h1 class="main-header">📄 Resume Optimizer AI</h1>', unsafe_allow_html=True)
    st.markdown("### Transform your resume to match any job description using AI")
    
    # Sidebar for configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # API Key input
        api_key = st.text_input(
            "OpenAI API Key",
            type="password",
            help="Enter your OpenAI API key. You can get one from https://platform.openai.com/api-keys",
            value=os.getenv('OPENAI_API_KEY', '')
        )
        
        if not api_key:
            st.warning("⚠️ Please enter your OpenAI API key to continue")
            st.stop()
        
        st.markdown("---")
        st.markdown("### 📋 Instructions")
        st.markdown("""
        1. Upload your resume (PDF, DOCX, or TXT)
        2. Enter the job description URL
        3. Click 'Optimize Resume'
        4. Review the analysis and download the optimized resume
        """)
    
    # Main content area
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.header("📤 Upload Resume")
        
        # File upload
        uploaded_file = st.file_uploader(
            "Choose a resume file",
            type=['pdf', 'docx', 'txt'],
            help="Supported formats: PDF, DOCX, TXT"
        )
        
        if uploaded_file:
            st.success(f"✅ File uploaded: {uploaded_file.name}")
            
            # Save uploaded file temporarily
            with tempfile.NamedTemporaryFile(delete=False, suffix=f".{uploaded_file.name.split('.')[-1]}") as tmp_file:
                tmp_file.write(uploaded_file.getvalue())
                tmp_file_path = tmp_file.name
    
    with col2:
        st.header("🔗 Job Description")
        
        # Job URL input
        job_url = st.text_input(
            "Enter job description URL",
            placeholder="https://example.com/job-posting",
            help="Paste the URL of the job posting you want to apply for"
        )
        
        if job_url:
            st.success("✅ Job URL entered")
    
    # Optimize button
    st.markdown("---")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        optimize_button = st.button(
            "🚀 Optimize Resume",
            type="primary",
            use_container_width=True,
            disabled=not (uploaded_file and job_url and api_key)
        )
    
    # Process optimization
    if optimize_button:
        if not uploaded_file or not job_url or not api_key:
            st.error("❌ Please upload a resume file and enter a job URL")
        else:
            try:
                with st.spinner("🔄 Analyzing resume and job description..."):
                    optimizer = ResumeOptimizer(api_key)
                    analysis, optimized_resume = optimizer.optimize_resume(tmp_file_path, job_url)
                
                # Clean up temporary file
                os.unlink(tmp_file_path)
                
                # Display results
                st.success("✅ Resume optimization complete!")
                
                # Metrics
                st.header("📊 Analysis Results")
                
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.markdown(f"""
                    <div class="metric-card">
                        <h3>Match Score</h3>
                        <h2>{analysis.get('match_score', 'N/A')}%</h2>
                    </div>
                    """, unsafe_allow_html=True)
                
                with col2:
                    st.markdown(f"""
                    <div class="metric-card">
                        <h3>Strengths</h3>
                        <h2>{len(analysis.get('strengths', []))}</h2>
                    </div>
                    """, unsafe_allow_html=True)
                
                with col3:
                    st.markdown(f"""
                    <div class="metric-card">
                        <h3>Improvements</h3>
                        <h2>{len(analysis.get('gaps', []))}</h2>
                    </div>
                    """, unsafe_allow_html=True)
                
                # Detailed analysis
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("✅ Strengths")
                    for strength in analysis.get('strengths', []):
                        st.markdown(f'<div class="strength-item">💪 {strength}</div>', unsafe_allow_html=True)
                
                with col2:
                    st.subheader("⚠️ Areas for Improvement")
                    for gap in analysis.get('gaps', []):
                        st.markdown(f'<div class="gap-item">🎯 {gap}</div>', unsafe_allow_html=True)
                
                # Keywords analysis
                if analysis.get('keyword_matches') or analysis.get('missing_keywords'):
                    st.subheader("🔑 Keywords Analysis")
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.write("**Matched Keywords:**")
                        for keyword in analysis.get('keyword_matches', []):
                            st.markdown(f"✅ {keyword}")
                    
                    with col2:
                        st.write("**Missing Keywords:**")
                        for keyword in analysis.get('missing_keywords', []):
                            st.markdown(f"❌ {keyword}")
                
                # Recommendations
                if analysis.get('recommendations'):
                    st.subheader("💡 Detailed Recommendations")
                    
                    for i, rec in enumerate(analysis.get('recommendations', []), 1):
                        st.markdown(f"""
                        <div class="recommendation-card">
                            <h4>Recommendation {i}: {rec.get('section', 'General')}</h4>
                            <p><strong>Current:</strong> {rec.get('current', 'N/A')}</p>
                            <p><strong>Suggested:</strong> {rec.get('suggested', 'N/A')}</p>
                            <p><strong>Reason:</strong> {rec.get('reason', 'N/A')}</p>
                        </div>
                        """, unsafe_allow_html=True)
                
                # Optimized resume
                st.header("📄 Optimized Resume")
                
                # Download button
                st.download_button(
                    label="📥 Download Optimized Resume",
                    data=optimized_resume,
                    file_name="optimized_resume.txt",
                    mime="text/plain"
                )
                
                # Display optimized resume
                with st.expander("👀 Preview Optimized Resume", expanded=True):
                    st.text_area("Optimized Resume", optimized_resume, height=400)
                
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
                if 'tmp_file_path' in locals():
                    os.unlink(tmp_file_path)

if __name__ == "__main__":
    main()
