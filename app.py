
from flask import Flask, jsonify, render_template, request, redirect, url_for
from pymongo import MongoClient
from dotenv import load_dotenv
import json
import os

app = Flask(__name__)

# Load environment variables
load_dotenv()

# MongoDB connection
mongo_uri = os.getenv("MONGO_URI")

client = MongoClient(
    mongo_uri,
    serverSelectionTimeoutMS=5000
)

db = client["student_database"]
collection = db["students"]


# Display frontend form
@app.route('/')
def home():
    return render_template('index.html')


# TASK 2: Submit form data
@app.route('/submit', methods=['POST'])
def submit():

    try:
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        course = request.form.get('course', '').strip()

        if not name or not email or not course:
            raise ValueError("All fields are required.")

        student_data = {
            "name": name,
            "email": email,
            "course": course
        }

        # Insert data into MongoDB
        collection.insert_one(student_data)

        # Redirect after successful insertion
        return redirect(url_for('success'))

    except Exception as e:

        # Display error on the same page
        return render_template(
            'index.html',
            error=str(e)
        )


# Success page
@app.route('/success')
def success():
    return render_template('success.html')


if __name__ == '__main__':
    app.run(debug=True)
