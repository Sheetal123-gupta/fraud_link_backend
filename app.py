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
