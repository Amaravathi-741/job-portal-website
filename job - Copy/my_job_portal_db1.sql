CREATE DATABASE my_job_portal_db1;
use  my_job_portal_db1;
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,   -- Unique ID for each user
    name VARCHAR(100) NOT NULL,          -- User's name
    email VARCHAR(100) NOT NULL UNIQUE,  -- User's email (must be unique)
    password VARCHAR(255) NOT NULL       -- User's hashed password
);
CREATE TABLE admins (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    password VARCHAR(255) NOT NULL,
    security_question VARCHAR(255) NOT NULL,
    security_answer VARCHAR(255) NOT NULL
);
INSERT INTO admins (name, password, security_question, security_answer)
VALUES ('Super Admin', 'admin123', 'Your favorite color?', 'Blue');
drop table if exists admins;
SELECT * FROM jobs;


USE my_job_portal_db1;
SELECT id, name, email, password FROM users;
describe users;
SELECT * FROM jobs WHERE category = 'System Administrator';
ALTER TABLE jobs ADD sub_category VARCHAR(100);
CREATE TABLE jobs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(200),
    company VARCHAR(200),
    location VARCHAR(100),
    experience VARCHAR(50),
    status VARCHAR(50) DEFAULT 'Active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
ALTER TABLE jobs ADD category VARCHAR(100);
SHOW COLUMNS FROM jobs LIKE 'title';



CREATE TABLE applications (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    job_id INT,
    status VARCHAR(50) DEFAULT 'Applied',
    applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (job_id) REFERENCES jobs(id) ON DELETE CASCADE
);
CREATE TABLE interviews (
    id INT AUTO_INCREMENT PRIMARY KEY,
    application_id INT,
    interview_date DATE,
    interview_time TIME,
    mode VARCHAR(50),
    link VARCHAR(255),
    FOREIGN KEY (application_id) REFERENCES applications(id) ON DELETE CASCADE
);
SELECT id,title from jobs;
ALTER TABLE interviews ADD location VARCHAR(100);
INSERT INTO jobs (title, category, company, location)
VALUES ('IT Support Engineer', '
IT & NETWORKING', 'WebSoft Pvt Ltd', 'Bangalore');
DESC jobs;
ALTER TABLE users ADD COLUMN role VARCHAR(20) DEFAULT 'user';

DESCRIBE applications;
select*from applications;
SELECT * FROM applications WHERE user_id = 6;
SELECT * FROM applications;
DESCRIBE interviews;
DESCRIBE users;
SELECT id, name, email, role FROM users;
SELECT DISTINCT category FROM jobs;
INSERT INTO jobs (title, company, location, status, category) VALUES
('Python Developer', 'Tech crop', 'Bangalore', 'Active', 'Software Engineering'),
('Java Developer', 'CodeWorks', 'Remote', 'Active', 'Software Engineering'),
('Frontend Developer', 'Websoft pvt', 'Hyderabad', 'Active', 'Software Engineering'),
('Software Engineer', 'ABC Tecnologies', 'Pune', 'Active', 'Software Engineering'),
('Data Analyst', 'Technova', 'Remote', 'Active', 'Software Engineering');

INSERT INTO jobs (title, company, location, status, category) VALUES
('Network Engineer', 'Net Solutions', 'Bangalore', 'Active', 'IT & NETWORKING'),
('System Administrator', 'Infra Tech', 'Chennai', 'Active', 'IT & NETWORKING'),
('Cyber Security Analyst', 'Cyber Sheild', 'Pune', 'Active', 'IT & NETWORKING'),
('Cloud Engineer', 'CloudsNova', 'Mumbai', 'Active', 'IT & NETWORKING');

INSERT INTO jobs (title, company, location, status, category) VALUES
('Digital Marketer', 'BrandWave Media', 'Bangalore', 'Active', 'MARKETING'),
('SEO Executive', 'RankBoost Agency', 'Chennai', 'Active', 'MARKETING'),
('Social Media Manager', ' ViralSpark', 'Remote', 'Active', 'MARKETING'),
('Marketing Executive', ' GrowthX Pvt Ltd', 'Coimbatore', 'Active', 'MARKETING'),
('Content Marketer', 'StoryLine Studio', 'Remote', 'Active', 'MARKETING');

INSERT INTO jobs (title, company, location, status, category) VALUES
('Doctor / Physician', 'City Care Hospital', 'Chennai', 'Active', 'Medical & Nursing'),
('Nurse', 'LifeLine Medical Center', 'Bangalore', 'Active', 'Medical & Nursing'),
('Pharmacist', 'HealthPlus Pharmacy', 'Coimbatore', 'Active', 'Medical & Nursing'),
('Lab Technician', 'MedTest Diagnostics', 'Hyderabad', 'Active', 'Medical & Nursing'),
('Medical Assistant', ' CareFirst Clinic', 'Remote / Onsite', 'Active', 'Medical & Nursing');

INSERT INTO jobs (title, company, location, status, category) VALUES
('Content Creator', 'CreatorHub', ' YouTube / Instagram', 'Active', 'Media & Entertainment'),
('Video Editor', 'Motion Studios', 'Remote', 'Active', 'Media & Entertainment'),
('Social Media Influencer', 'Trendify', 'Instagram / TikTok', 'Active', 'Media & Entertainment'),
('Photographer', 'FrameWorks', 'Chennai', 'Active', 'Media & Entertainment'),
('Animator', 'PixelMotion', 'Remote', 'Active', 'Media & Entertainment');

INSERT INTO jobs (title, company, location, status, category) VALUES
('Accountant', 'Prime Finance Ltd', 'Chennai', 'Active', 'FINANCE'),
('Financial Analyst', ' Growth Capital', 'Bangalore', 'Active', 'FINANCE'),
('Banking Executive', ' National Bank Group', 'Mumbai', 'Active', 'FINANCE'),
('Accounts Executive', 'SmartBooks Pvt Ltd', 'Coimbatore', 'Active', 'FINANCE'),
('Tax Consultant', ' LegalTax Advisors', 'Remote', 'Active', 'FINANCE');

INSERT INTO jobs (title, company, location, status, category) VALUES
('UI/UX Designer', ' Creative Labs', 'Bangalore', 'Active', 'Design'),
('Graphic Designer', 'BrandCraft Studio', 'Chennai', 'Active', 'Design'),
('Product Designer', ' InnovateTech', 'Remote', 'Active', 'Design'),
('Visual Designer', ' PixelWorks', 'Hyderabad', 'Active', 'Design'),
('Interaction Designer', 'UXFlow', 'Remote / Onsite', 'Active', 'Design');
SELECT title, category FROM jobs;






describe interviews;
select*from jobs;

