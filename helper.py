import PyPDF2
import nltk
nltk.download('stopwords')
nltk.download('punkt')
nltk.download('punkt_tab')
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

stemmer = PorterStemmer()
stop_words = set(stopwords.words('english'))

# Skills list
skills = [
    # Technical
    "python", "java", "sql", "flask", "django",
    "docker", "html", "css", "javascript",
    "machine learning", "deep learning",
    "pandas", "numpy", "react", "nodejs",
    "mongodb", "mysql", "postgresql",
    "git", "linux", "aws", "nlp",
    "scikit-learn", "tensorflow", "keras",
    "fastapi", "streamlit", "opencv",
    "data analysis", "data science",
    "artificial intelligence", "api",
    "object oriented", "oop",
    # Soft skills
    "communication", "leadership",
    "teamwork", "management",
    "problem solving", "analytical",
    "creative", "organized"
]

# Extract text from PDF
def extract_text(pdf_file):
    reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    # Clean text
    text = " ".join(text.split())
    return text.lower()

# Get matched and missing skills
def get_skills(resume_text, job_text):
    resume_skills = []
    job_skills = []

    # Already lowercase from extract_text
    resume_lower = resume_text.lower()
    job_lower = job_text.lower()

    # Remove extra spaces
    resume_lower = " ".join(resume_lower.split())
    job_lower = " ".join(job_lower.split())

    for skill in skills:
        skill_lower = skill.lower()
        if skill_lower in resume_lower:
            resume_skills.append(skill)
        if skill_lower in job_lower:
            job_skills.append(skill)

    matched = set(resume_skills) & set(job_skills)
    missing = set(job_skills) - set(resume_skills)

    return matched, missing

# Calculate match score
def get_score(resume_text, job_text):
    matched, missing = get_skills(resume_text, job_text)

    total = len(matched) + len(missing)

    if total == 0:
        return 0

    score = (len(matched) / total) * 100

    return round(score)