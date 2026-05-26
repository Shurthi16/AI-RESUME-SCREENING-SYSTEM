import os
from pathlib import Path

def get_resume_files(folder_path):
    """Get all PDF files from resumes folder"""
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
        return []
    
    pdf_files = [f for f in os.listdir(folder_path) 
                if f.lower().endswith('.pdf')]
    return [os.path.join(folder_path, f) for f in pdf_files]

def read_job_description(file_path):
    """Read job description from text file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        # Create sample job description if not exists
        sample_jd = """Senior Python Developer

Requirements:
- 5+ years experience with Python development
- Strong knowledge of Django and Flask frameworks
- Experience with RESTful APIs and microservices
- Proficiency in SQL and database design
- Familiarity with AWS cloud services
- Experience with Docker and CI/CD pipelines
- Bachelor's degree in Computer Science or related field

Responsibilities:
- Design and develop scalable web applications
- Write clean, maintainable code with unit tests
- Collaborate with frontend developers and product managers
- Optimize application performance and security
- Participate in code reviews and mentor junior developers
"""
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(sample_jd)
        return sample_jd