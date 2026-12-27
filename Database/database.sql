CREATE DATABASE smart_job_portal;
USE smart_job_portal;
CREATE TABLE jobs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(100),
    company VARCHAR(100),
    location VARCHAR(100),
    salary DECIMAL(10,2)
);
CREATE TABLE applications (
    id INT AUTO_INCREMENT PRIMARY KEY,
    job_id INT,
    name VARCHAR(100),
    email VARCHAR(100),
    status VARCHAR(50) DEFAULT 'Applied',
    FOREIGN KEY (job_id) REFERENCES jobs(id)
);