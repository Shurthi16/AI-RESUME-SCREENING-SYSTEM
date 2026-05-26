# AI Resume Screening System

A beginner-friendly AI tool that automatically screens resumes against job descriptions using NLP techniques.

## ✨ Features
- Extract text from PDF resumes
- Calculate relevance scores (0-100%) using TF-IDF
- Detect technical skills from resumes
- Simple web interface with Streamlit
- Export results to CSV

## 🚀 Getting Started



# Create new environment
conda create -n resume-screening python=3.11 -y

# Activate environment
conda activate resume-screening

# Install packages (no compilation needed!)
conda install scikit-learn pandas numpy -y
pip install streamlit pdfplumber

# Run your app
streamlit run app.py

You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://10.10.47.172:8501