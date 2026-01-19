#!/usr/bin/env python3
"""
Test script to verify installation and basic functionality
"""

import sys
import importlib

def test_imports():
    """Test if all required packages can be imported"""
    required_packages = [
        'openai',
        'docx',
        'PyPDF2',
        'requests',
        'bs4',
        'streamlit',
        'pandas',
        'nltk'
    ]
    
    print("Testing package imports...")
    failed_imports = []
    
    for package in required_packages:
        try:
            importlib.import_module(package)
            print(f"✅ {package}")
        except ImportError as e:
            print(f"❌ {package}: {e}")
            failed_imports.append(package)
    
    if failed_imports:
        print(f"\n❌ Failed to import: {', '.join(failed_imports)}")
        print("Please install missing packages with: pip install -r requirements.txt")
        return False
    else:
        print("\n✅ All packages imported successfully!")
        return True

def test_resume_agent():
    """Test if ResumeOptimizer can be instantiated"""
    try:
        from resume_agent import ResumeOptimizer
        print("✅ ResumeOptimizer class imported successfully")
        return True
    except ImportError as e:
        print(f"❌ Failed to import ResumeOptimizer: {e}")
        return False

def main():
    print("="*50)
    print("RESUME OPTIMIZER AI - INSTALLATION TEST")
    print("="*50)
    
    # Test imports
    imports_ok = test_imports()
    
    # Test resume agent
    agent_ok = test_resume_agent()
    
    print("\n" + "="*50)
    if imports_ok and agent_ok:
        print("✅ INSTALLATION SUCCESSFUL!")
        print("\nNext steps:")
        print("1. Set your OpenAI API key: export OPENAI_API_KEY='your_key_here'")
        print("2. Run the web app: streamlit run streamlit_app.py")
        print("3. Or run the CLI: python resume_agent.py --help")
    else:
        print("❌ INSTALLATION ISSUES DETECTED")
        print("Please fix the issues above before proceeding")
    
    print("="*50)

if __name__ == "__main__":
    main()
