CREATE DATABASE resume_db;
USE resume_db;

CREATE TABLE resumes(
id INT AUTO_INCREMENT PRIMARY KEY,
resume_text TEXT
);

CREATE TABLE jobs(
id INT AUTO_INCREMENT PRIMARY KEY,
job_title VARCHAR(200),
job_description TEXT
);
