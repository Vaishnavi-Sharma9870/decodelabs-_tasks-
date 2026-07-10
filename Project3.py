
# AI Recommendation Logic - Project 3

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Step 1: Create a sample dataset
data = {
    'Job_Role': [
        'Data Scientist',
        'Backend Developer',
        'Cloud Engineer',
        'DevOps Engineer',
        'System Administrator'
    ],
    'Skills': [
        'Python SQL Machine Learning Data Analysis',
        'Java Python SQL APIs',
        'AWS Cloud Docker Kubernetes Automation',
        'Docker Kubernetes CI/CD Cloud Python',
        'Linux Networking Security Administration'
    ]
}

df = pd.DataFrame(data)

# Step 2: Take user input
user_input = input("Enter your skills separated by commas: ")
user_profile = [user_input]

# Step 3: Combine user input with dataset
combined_skills = df['Skills'].tolist() + user_profile

# Step 4: Apply TF-IDF vectorization
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(combined_skills)

# Step 5: Calculate cosine similarity
similarity_scores = cosine_similarity(tfidf_matrix[-1], tfidf_matrix[:-1])

# Step 6: Sort and display top matches
df['Similarity'] = similarity_scores[0]
recommendations = df.sort_values(by='Similarity', ascending=False).head(3)

print("\nTop 3 Recommended Job Roles for You:")
for i, row in recommendations.iterrows():
    print(f"{row['Job_Role']}  →  Match Score: {round(row['Similarity'], 2)}")
