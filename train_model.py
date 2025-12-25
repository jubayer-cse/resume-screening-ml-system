from sklearn.feature_extraction.text import TfidfVectorizer
import pickle

jobs = [
"Python Machine Learning Intern with data analysis skills",
"Web Developer with PHP and MySQL experience",
"Data Analyst with SQL and Python"
]

vectorizer = TfidfVectorizer(stop_words='english')
X = vectorizer.fit_transform(jobs)

pickle.dump(vectorizer, open("model.pkl","wb"))
