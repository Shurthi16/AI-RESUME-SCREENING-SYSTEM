import pdfplumber
import re

def extract_text_from_pdf(pdf_path):
    """Extract raw text from PDF file"""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            text = ""
            for page in pdf.pages:
                text += page.extract_text() + "\n"
        return clean_text(text)
    except Exception as e:
        print(f"Error reading {pdf_path}: {str(e)}")
        return ""

def clean_text(text):
    """Clean extracted text"""
    # Remove extra whitespace and special characters
    text = re.sub(r'\n+', '\n', text)
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[^\x00-\x7F]+', ' ', text)  # Remove non-ASCII
    return text.strip()

def extract_skills(text):
    """Simple skill extraction using keyword matching"""
    # Common tech skills - expand this list as needed
    tech_skills = [
        'python', 'java', 'javascript', 'react', 'node.js', 'sql', 'mysql', 
        'machine learning', 'deep learning', 'tensorflow', 'pytorch', 'aws', 
        'docker', 'kubernetes', 'git', 'html', 'css', 'django', 'flask', 
        'pandas', 'numpy', 'tableau', 'power bi', 'excel', 'r', 'c++', 'c#'
    ]
    
    found_skills = []
    text_lower = text.lower()
    
    for skill in tech_skills:
        if skill in text_lower:
            found_skills.append(skill.title())
    
    return list(set(found_skills))  # Remove duplicates