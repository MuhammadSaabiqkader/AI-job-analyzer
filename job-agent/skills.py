import re

# One skill per line. After "=", other spellings separated by "|".
_LIST = r"""
Python
Java
JavaScript
TypeScript
C=C programming|C language|Embedded C
C++
C#
Go=Golang
PHP
Kotlin
Swift
R=R programming|RStudio
HTML=HTML5?
CSS=CSS3?
React=React(?:\.?js)?
Angular
Vue=Vue(?:\.?js)?
Node.js=Node\.?js
Express=Express\.?js
Django
Flask
FastAPI
Spring Boot
.NET=\.NET|ASP\.NET
Android
Flutter
Tailwind CSS=Tailwind
APIs=APIs?|FastAPI|RESTful
SQL
MySQL
SQL=SQL|MySQL|PostgreSQL|Postgres|SQLite
MongoDB
Oracle
Git=Git|GitHub|GitLab
Docker
Kubernetes
Jenkins
CI/CD
AWS
Azure
Google Cloud=Google Cloud|GCP
Linux
DevOps
Networking=Networking|TCP/IP
Cybersecurity=Cyber ?security|Information Security
Software Testing=Software Testing|Manual Testing
Selenium
Data Structures
OOP=OOP|Object[- ]Oriented
Agile=Agile|Scrum
Jira
Machine Learning=Machine Learning|ML
Deep Learning
Artificial Intelligence=Artificial Intelligence|AI
NLP=NLP|Natural Language Processing
Computer Vision
Generative AI=Generative AI|GenAI
LLM=LLMs?|Large Language Models?
RAG
LangChain
TensorFlow
PyTorch
Scikit-learn=Scikit-?learn|sklearn
Pandas
NumPy
Data Analysis=Data Analy(?:sis|tics)
Statistics
Power BI=Power ?BI
Tableau
Excel=Microsoft Excel|MS Excel|Excel(?! (?:in|at)\b)
Spark=Apache Spark|PySpark
Hadoop
ETL
AutoCAD
SolidWorks
CATIA
ANSYS
Revit
STAAD Pro=STAAD(?:\.| )?Pro
MATLAB
PLC
SCADA
Embedded Systems
Arduino
IoT=IoT|Internet of Things
VLSI
Verilog
PCB Design
Circuit Design
CNC
HVAC
Thermodynamics
Quality Control=Quality Control|QA/QC
Six Sigma
Lean Manufacturing
Supply Chain
Project Management
Accounting
Tally
SAP
Financial Analysis
Digital Marketing
SEO
Sales
Customer Service
Recruitment
Content Writing
Graphic Design
Figma
Photoshop
Communication
Teamwork
Leadership
Problem Solving=Problem[- ]Solving
"""

SKILLS = {}
for line in _LIST.strip().splitlines():
    name, _, pattern = line.partition("=")
    SKILLS[name] = re.compile(
        rf"(?<![\w+#])(?:{pattern or re.escape(name)})(?![\w+#])",
        re.IGNORECASE,
    )