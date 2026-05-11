Resume Matching Project
==========================

Overview
------------

This project is a simple resume matching system that uses natural language processing (NLP) and machine learning techniques to match resumes with job descriptions. The system calculates the similarity between the skills listed in a resume and the required skills listed in a job description, and returns the top matching resumes.

Features
------------
Resume and Job Description Parsing: The system can parse resumes and job descriptions from text files and extract the relevant information.
Skill Normalization: The system normalizes the skills listed in the resumes and job descriptions to ensure consistent formatting and spelling.
TF-IDF Calculation: The system calculates the TF-IDF (Term Frequency-Inverse Document Frequency) values for each skill in the resumes and job descriptions.
Similarity Calculation: The system calculates the similarity between the skills listed in a resume and the required skills listed in a job description.
Ranking: The system returns the top matching resumes for each job description.

Requirements
------------
Python 3.x: The system is built using Python 3.x and requires a compatible version to run.
Text Files: The system requires text files containing the resumes and job descriptions.
Skill Aliases: The system requires a list of skill aliases to normalize the skills listed in the resumes and job descriptions.

Installation
------------
Clone the repository using git clone https://github.com/username/resume-matching.git
Install the required libraries using pip install -r requirements.txt
Create a text file containing the resumes and job descriptions
Run the system using python main.py

Usage
-----
Create a text file containing the resumes, with each line in the format Resume ID,Raw Skills
Create a text file containing the job descriptions, with each line in the format JD ID,Required Skills,Preferred Skills
Run the system using python main.py
The system will output the top matching resumes for each job description

Example Use Case
-------------------

Suppose we have the following resumes and job descriptions:

resumes.txt:
