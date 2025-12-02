import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB

# ------------------------------
# Train phishing URL model
# ------------------------------

phish_data = pd.read_csv('phishing_site_urls.csv')
print("Phishing labels:", phish_data['status'].unique()) 


X_train, X_test, y_train, y_test = train_test_split(
    phish_data['url'], phish_data['status'], test_size=0.2, random_state=42
)

pipeline_url = make_pipeline(
    CountVectorizer(stop_words='english'),
    LogisticRegression(class_weight="balanced", max_iter=1000)
)
pipeline_url.fit(X_train, y_train)

# Save phishing model
pickle.dump(pipeline_url, open('phishing.pkl', 'wb'))
print("✅ phishing.pkl saved!")

# ------------------------------
# Train spam email model
# ------------------------------
# Make sure you have a dataset with columns: "EmailText" and "Label"
spam_data = pd.read_csv('sheetal.csv')
print("Spam labels:", spam_data['label'].unique())
#print("Available email dataset ",spam_data.columns)
print(spam_data.head())
X_train, X_test, y_train, y_test = train_test_split(
    spam_data['sms'], spam_data['label'], test_size=0.2, random_state=42
)

pipeline_email = make_pipeline(
    CountVectorizer(stop_words='english'),
    MultinomialNB()
)
pipeline_email.fit(X_train, y_train)

# Save spam email model
pickle.dump(pipeline_email, open('spam_mail_model.pkl', 'wb'))
print("✅ spam_mail_model.pkl saved!")
