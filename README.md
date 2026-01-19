# Resume Optimizer AI

An intelligent resume optimization tool that uses OpenAI's GPT-4 to analyze and improve your resume based on specific job descriptions.

## Features

- 📄 **Multi-format Support**: Works with PDF, DOCX, and TXT resume files
- 🔗 **URL Job Extraction**: Automatically extracts job descriptions from URLs
- 🤖 **AI-Powered Analysis**: Uses OpenAI GPT-4 for intelligent resume analysis
- 📊 **Detailed Metrics**: Provides match scores, strengths, gaps, and recommendations
- 🎯 **Keyword Optimization**: Identifies missing keywords and suggests improvements
- 💡 **Actionable Recommendations**: Specific suggestions for each resume section
- 🌐 **Web Interface**: Easy-to-use Streamlit web application
- 📥 **Export Options**: Download optimized resume as text file

## Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd ResumeGen
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
cp .env.example .env
# Edit .env and add your OpenAI API key
```

## Usage

### Web Interface (Recommended)

1. Start the Streamlit app:
```bash
streamlit run streamlit_app.py
```

2. Open your browser to `http://localhost:8501`

3. Upload your resume and enter a job description URL

4. Click "Optimize Resume" and review the results

### Command Line Interface

```bash
python resume_agent.py --resume path/to/resume.pdf --job-url "https://example.com/job-posting" --api-key your_api_key
```

Optional parameters:
- `--output`: Specify output file name (default: optimized_resume.txt)

## How It Works

1. **Resume Extraction**: Extracts text from uploaded resume files (PDF, DOCX, TXT)
2. **Job Description Scraping**: Scrapes job descriptions from provided URLs
3. **AI Analysis**: Uses OpenAI GPT-4 to analyze resume against job requirements
4. **Optimization**: Generates an improved resume with:
   - Better keyword matching
   - Improved action verbs
   - Tailored professional summary
   - Enhanced skill highlighting
   - ATS-friendly formatting

## Analysis Features

- **Match Score**: Percentage compatibility between resume and job
- **Strengths**: Identifies matching skills and experiences
- **Gaps**: Highlights missing requirements
- **Keyword Analysis**: Matches and missing keywords
- **Section-specific Recommendations**: Detailed suggestions for each resume section
- **Action Verb Suggestions**: Powerful verbs to strengthen descriptions

## Supported File Formats

- **PDF**: `.pdf` files
- **Word Documents**: `.docx` and `.doc` files
- **Text Files**: `.txt` files

## Requirements

- Python 3.8+
- OpenAI API key
- Internet connection (for job description scraping)

## API Usage

```python
from resume_agent import ResumeOptimizer

# Initialize optimizer
optimizer = ResumeOptimizer(api_key="your_api_key")

# Optimize resume
analysis, optimized_resume = optimizer.optimize_resume(
    resume_file_path="resume.pdf",
    job_url="https://example.com/job-posting"
)

# Access analysis results
print(f"Match Score: {analysis['match_score']}%")
print(f"Strengths: {analysis['strengths']}")
print(f"Gaps: {analysis['gaps']}")
```

## Error Handling

The tool includes comprehensive error handling for:
- Invalid file formats
- Network issues when scraping job descriptions
- OpenAI API errors
- File reading errors

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT License - see LICENSE file for details

## Support

For issues and questions, please open an issue on GitHub.
# ResumeGen
