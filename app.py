from flask import Flask, render_template
from datetime import datetime, timedelta

app = Flask(__name__)

# Dummy Data
SPEAKERS = [
    {"id": 1, "first_name": "Alice", "last_name": "Johnson", "linkedin": "https://www.linkedin.com/in/alicejohnson", "role": "Cloud Architect"},
    {"id": 2, "first_name": "Bob", "last_name": "Smith", "linkedin": "https://www.linkedin.com/in/bobsmith", "role": "Data Engineer"},
    {"id": 3, "first_name": "Charlie", "last_name": "Davis", "linkedin": "https://www.linkedin.com/in/charliedavis", "role": "DevOps Specialist"},
    {"id": 4, "first_name": "Diana", "last_name": "Evans", "linkedin": "https://www.linkedin.com/in/dianaevans", "role": "ML Researcher"},
    {"id": 5, "first_name": "Ethan", "last_name": "Brown", "linkedin": "https://www.linkedin.com/in/ethanbrown", "role": "Security Consultant"},
    {"id": 6, "first_name": "Fiona", "last_name": "Wilson", "linkedin": "https://www.linkedin.com/in/fionawilson", "role": "Product Manager"},
    {"id": 7, "first_name": "George", "last_name": "Miller", "linkedin": "https://www.linkedin.com/in/georgemiller", "role": "Backend Developer"},
    {"id": 8, "first_name": "Hannah", "last_name": "Moore", "linkedin": "https://www.linkedin.com/in/hannahmoore", "role": "Frontend Developer"},
]

# Helper to find speaker by ID
def get_speaker(id):
    return next((s for s in SPEAKERS if s["id"] == id), None)

TALKS = [
    {
        "id": 101,
        "title": "Welcome & Keynote: The Future of Cloud",
        "speakers": [get_speaker(1)],
        "category": "Keynote",
        "description": "Kick off the day with an inspiring look at where cloud technology is heading.",
        "time": "09:00 AM - 10:00 AM"
    },
    {
        "id": 102,
        "title": "Mastering Kubernetes on GKE",
        "speakers": [get_speaker(3), get_speaker(7)],
        "category": "Infrastructure",
        "description": "Deep dive into managing containerized applications with Kubernetes.",
        "time": "10:15 AM - 11:15 AM"
    },
    {
        "id": 103,
        "title": "BigQuery for Data Warehousing",
        "speakers": [get_speaker(2)],
        "category": "Data",
        "description": "Learn how to analyze petabytes of data using BigQuery.",
        "time": "11:30 AM - 12:30 PM"
    },
    {
        "id": 104,
        "title": "Lunch Break",
        "speakers": [],
        "category": "Break",
        "description": "Enjoy a healthy lunch and network with peers.",
        "time": "12:30 PM - 01:30 PM"
    },
    {
        "id": 105,
        "title": "Serverless Architectures with Cloud Run",
        "speakers": [get_speaker(1), get_speaker(6)],
        "category": "Serverless",
        "description": "Build scalable applications without managing servers.",
        "time": "01:30 PM - 02:30 PM"
    },
    {
        "id": 106,
        "title": "AI & ML with Vertex AI",
        "speakers": [get_speaker(4)],
        "category": "AI/ML",
        "description": "End-to-end machine learning platform introduction.",
        "time": "02:45 PM - 03:45 PM"
    },
    {
        "id": 107,
        "title": "Securing Your Cloud Environment",
        "speakers": [get_speaker(5)],
        "category": "Security",
        "description": "Best practices for IAM, VPC Service Controls, and more.",
        "time": "04:00 PM - 05:00 PM"
    },
    {
        "id": 108,
        "title": "Building Modern Web Apps",
        "speakers": [get_speaker(8)],
        "category": "App Dev",
        "description": "Using Firebase and Cloud Functions for rapid development.",
        "time": "05:15 PM - 06:15 PM"
    }
]

@app.route('/')
def index():
    today = datetime.now().strftime("%B %d, %Y")
    location = "Google Fiber Space, Austin, TX"
    return render_template('index.html', date=today, location=location, talks=TALKS)

if __name__ == '__main__':
    app.run(debug=True)
