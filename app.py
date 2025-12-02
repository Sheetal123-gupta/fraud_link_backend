'''
from flask import Flask, render_template, request
import pickle
from sklearn.feature_extraction.text import CountVectorizer  # or TfidfVectorizer

app = Flask(__name__)

# Load the vectorizer once at the start
vectorizer = pickle.load(open('spam_mail_vectorizer.pkl', 'rb'))

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/OurTeam')
def our_team():
    return render_template('OurTeam.html')

@app.route('/Notification')
def notification():
    return render_template('Notification.html')

@app.route('/Login')
def login():
    return render_template('Login.html')

@app.route('/search_url', methods=['POST'])
def search_url():
    query = request.form['query']
    
    # Load the URL model
    url_model = pickle.load(open('phishing.pkl', 'rb'))
    
    # Transform the query using the fitted vectorizer
    query_transformed = vectorizer.transform([query])
    
    # Predict
    result = url_model.predict(query_transformed)
    
    return '<h1>The URL is ' + ('Safe' if result[0] == 'good' else 'Unsafe') + '</h1>'

@app.route('/search_email', methods=['POST'])
def search_email():
    email_content = request.form['email']
    
    # Transform the email content
    email_content_transformed = vectorizer.transform([email_content])
    
    # Load the email model
    email_model = pickle.load(open('trash/spam_mail_model.pkl', 'rb'))
    
    # Predict
    result = email_model.predict(email_content_transformed)
    
    return '<h1>The email is ' + ('Safe' if result[0] == 'good' else 'Unsafe') + '</h1>'

if __name__ == "__main__":
    app.run(debug=True, port=5001)
'''


'''
from flask import Flask, render_template, request
import pickle
from sklearn.feature_extraction.text import CountVectorizer

app = Flask(__name__)

# Load the phishing pipeline model (includes CountVectorizer + LogisticRegression)
url_model = pickle.load(open('phishing.pkl', 'rb'))

# Load the spam email pipeline model (same idea, must be saved as a pipeline)
email_model = pickle.load(open('spam_mail_model.pkl', 'rb'))

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/OurTeam')
def our_team():
    return render_template('OurTeam.html')

@app.route('/Notification')
def notification():
    return render_template('Notification.html')

@app.route('/Login')
def login():
    return render_template('Login.html')

@app.route('/search_url', methods=['POST'])
def search_url():
    query = request.form['query']
    
    # Directly use pipeline (it does vectorizer + predict inside)
    result = url_model.predict([query])
    
    return '<h1>The URL is ' + ('Safe' if result[0] == 'good' else 'Unsafe') + '</h1>'

@app.route('/search_email', methods=['POST'])
def search_email():
    email_content = request.form['email']
    
    # Directly use pipeline
    result = email_model.predict([email_content])
    
    return '<h1>The email is ' + ('Safe' if result[0] == 'good' else 'Unsafe') + '</h1>'

if __name__ == "__main__":
    app.run(debug=True, port=5001)
'''


from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
from pymongo import MongoClient

app = Flask(__name__)
CORS(app)  # allow requests from React

# Load trained models
url_model = pickle.load(open("phishing.pkl", "rb"))
email_model = pickle.load(open("spam_mail_model.pkl", "rb"))

# Connect MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["contact_db"]
messages_collection = db["messages"]

@app.route("/api/check_url", methods=["POST"])
def check_url():
    data = request.get_json()
    url = data.get("url", "")

    prediction = url_model.predict([url])[0]
    print("DEBUG URL PREDICTION :- ",prediction)
    return jsonify({"url": url, "result": "Safe" if prediction == "legitimate" else "Unsafe"})

@app.route("/api/check_email", methods=["POST"])
def check_email():
    data = request.get_json()
    email_content = data.get("emailContent", "")

    prediction = email_model.predict([email_content])[0]
    print("DEBUG EMAIL PROTECTION :- ",prediction)
    return jsonify({"content": email_content, "result": "Safe" if prediction == 0 else "Spam"})

@app.route("/api/contact", methods=["POST"])
def contact():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400
    
    messages_collection.insert_one(data)
    return jsonify({"message": "Contact form submitted successfully!"}), 201

if __name__ == "__main__":
    app.run(debug=True, port=5000)
