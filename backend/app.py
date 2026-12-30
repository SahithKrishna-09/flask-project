

from flask import Flask, request
from pymongo import MongoClient
from dotenv import load_dotenv
from pathlib import Path
import os

app = Flask(__name__)

# Load .env file from the root project folder
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)

# Get MongoDB connection URL
mongo_uri = os.getenv("MONGO_URI")

if not mongo_uri:
    raise ValueError("MONGO_URI not found. Please check your root .env file.")

# Connect to MongoDB Atlas
client = MongoClient(
    mongo_uri,
    serverSelectionTimeoutMS=5000
)
# Test MongoDB connection
try:
    client.admin.command('ping')
    print("MongoDB connected successfully!")
except Exception as e:
    print("MongoDB connection failed:", e)

# Select database and collection
db = client["student_database"]
todo_collection = db["todo_items"]


# Check whether Flask backend is running
@app.route('/')
def home():
    return "Flask backend is running successfully!"


# Receive To-Do form data from Express frontend
@app.route('/submittodoitem', methods=['POST'])
def submit_todo_item():

    try:
        # Receive JSON data from Express
        data = request.get_json()

        if not data:
            return {"error": "Invalid JSON data"}, 400

        # Extract form values
        item_name = data.get('itemName', '').strip()
        item_description = data.get('itemDescription', '').strip()

        # Validate input
        if not item_name or not item_description:
            return {"error": "Both fields are required"}, 400

        # Prepare data for MongoDB
        todo_data = {
            "itemName": item_name,
            "itemDescription": item_description
        }

        # Insert data into MongoDB
        todo_collection.insert_one(todo_data)

        return {
            "message": "To-Do item submitted successfully!"
        }, 200

    except Exception as e:
        print("Error:", e)

        return {
            "error": "Unable to save To-Do item. Please try again."
        }, 500


# Run Flask application
if __name__ == '__main__':
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=False
    )
