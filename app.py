

from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
from dotenv import load_dotenv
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
todo_collection = db["todo_items"]


# Display To-Do form
@app.route('/')
def home():
    return render_template('index.html')


# Submit To-Do item
@app.route('/submittodoitem', methods=['POST'])
def submit_todo_item():

    try:
        item_name = request.form.get('itemName', '').strip()
        item_description = request.form.get('itemDescription', '').strip()

        if not item_name or not item_description:
            raise ValueError("Both fields are required.")

        todo_data = {
            "itemName": item_name,
            "itemDescription": item_description
        }

        # Insert data into MongoDB
        todo_collection.insert_one(todo_data)

        return redirect(url_for('success'))

    except Exception as e:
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
