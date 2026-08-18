"""
Master skills taxonomy used for extraction and matching.
Organized by category purely for readability -- extraction treats it as one flat set.
"""

SKILLS_DB = {
    "Programming Languages": [
        "Python", "Java", "JavaScript", "TypeScript", "C++", "C#", "C", "Go", "Golang",
        "Rust", "Ruby", "PHP", "Swift", "Kotlin", "Scala", "R", "MATLAB", "Perl",
        "Dart", "Objective-C", "Shell Scripting", "Bash", "SQL", "HTML", "CSS"
    ],
    "Web Frameworks": [
        "React", "Angular", "Vue.js", "Vue", "Next.js", "Nuxt.js", "Django", "Flask",
        "FastAPI", "Spring Boot", "Spring", "Express.js", "Express", "Node.js", "Node",
        "Ruby on Rails", "ASP.NET", "Laravel", "Svelte", "jQuery", "Bootstrap", "Tailwind CSS"
    ],
    "Databases": [
        "MySQL", "PostgreSQL", "MongoDB", "SQLite", "Oracle", "Microsoft SQL Server",
        "Redis", "Cassandra", "DynamoDB", "Elasticsearch", "Firebase", "MariaDB",
        "Neo4j", "CouchDB", "Snowflake", "BigQuery"
    ],
    "Cloud & DevOps": [
        "AWS", "Azure", "Google Cloud Platform", "GCP", "Docker", "Kubernetes",
        "Jenkins", "CI/CD", "Terraform", "Ansible", "Git", "GitHub", "GitLab",
        "CircleCI", "Linux", "Nginx", "Apache", "Cloud Computing", "Microservices",
        "Serverless", "Lambda", "EC2", "S3"
    ],
    "Data Science & AI/ML": [
        "Machine Learning", "Deep Learning", "Natural Language Processing", "NLP",
        "Computer Vision", "TensorFlow", "PyTorch", "Keras", "Scikit-learn",
        "Pandas", "NumPy", "Data Analysis", "Data Visualization", "Matplotlib",
        "Seaborn", "Power BI", "Tableau", "Statistics", "Neural Networks",
        "Artificial Intelligence", "Big Data", "Hadoop", "Spark", "ETL",
        "Data Engineering", "OpenCV", "LLM", "Generative AI"
    ],
    "Testing & QA": [
        "Unit Testing", "Selenium", "Pytest", "JUnit", "Test Automation",
        "Manual Testing", "Cypress", "TDD", "QA"
    ],
    "Tools & Platforms": [
        "Jira", "Confluence", "Slack", "Postman", "VS Code", "IntelliJ",
        "Figma", "Excel", "PowerPoint", "SAP", "Salesforce", "REST API",
        "GraphQL", "API Development", "Agile", "Scrum", "Kanban"
    ],
    "Mobile": [
        "Android", "iOS", "React Native", "Flutter", "Xamarin"
    ],
    "Soft Skills": [
        "Communication", "Leadership", "Teamwork", "Problem Solving",
        "Project Management", "Time Management", "Critical Thinking",
        "Collaboration", "Analytical Skills", "Adaptability", "Mentoring",
        "Presentation Skills", "Stakeholder Management"
    ],
    "Education Keywords": [
        "Bachelor", "Master", "PhD", "B.Tech", "M.Tech", "B.Sc", "M.Sc", "MBA",
        "B.E.", "M.E.", "Computer Science", "Information Technology",
        "Software Engineering", "Data Science", "Electronics"
    ],
}

# Flattened set of every skill string (used for regex extraction)
ALL_SKILLS = sorted({skill for group in SKILLS_DB.values() for skill in group})
