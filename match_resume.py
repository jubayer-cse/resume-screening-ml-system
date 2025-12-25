import pickle
import mysql.connector
from sklearn.metrics.pairwise import cosine_similarity

vectorizer = pickle.load(open("model.pkl","rb"))

db = mysql.connector.connect(host="localhost",user="root",password="",database="resume_db")
cur = db.cursor()
cur.execute("SELECT resume_text FROM resumes ORDER BY id DESC LIMIT 1")
resume = cur.fetchone()[0]

jobs = [
"Python Machine Learning Intern with data analysis skills",
"Web Developer with PHP and MySQL experience",
"Data Analyst with SQL and Python"
]

resume_vec = vectorizer.transform([resume])
job_vec = vectorizer.transform(jobs)

scores = cosine_similarity(resume_vec, job_vec)[0]

for i,score in enumerate(scores):
    print(f"Job {i+1} Match Score: {round(score,2)}")
