from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

def calculate_relevance(resume_text, job_description):
    """
    Calculate relevance score between resume and job description
    using TF-IDF and cosine similarity
    """
    # Combine texts for vectorization
    documents = [resume_text, job_description]
    
    # Create TF-IDF vectors
    vectorizer = TfidfVectorizer(
        stop_words='english',
        ngram_range=(1, 2),  # Consider single words and phrases
        max_features=500
    )
    
    tfidf_matrix = vectorizer.fit_transform(documents)
    
    # Calculate cosine similarity
    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    
    # Convert to percentage score (0-100)
    relevance_score = round(similarity * 100, 2)
    
    # Get important matching keywords
    resume_vec = tfidf_matrix[0].toarray()[0]
    job_vec = tfidf_matrix[1].toarray()[0]
    
    # Get feature names (words/phrases)
    feature_names = vectorizer.get_feature_names_out()
    
    # Find top matching keywords
    matching_keywords = []
    for i in range(len(feature_names)):
        if resume_vec[i] > 0 and job_vec[i] > 0:
            matching_keywords.append(feature_names[i])
    
    # Return top 10 keywords
    top_keywords = sorted(matching_keywords, key=lambda x: len(x.split()), reverse=True)[:10]
    
    return relevance_score, top_keywords