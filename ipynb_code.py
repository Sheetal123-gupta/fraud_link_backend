
pip install selenium


pip install wordcloud


import pandas as pd # use for data manipulation and analysis
import numpy as np # use for multi-dimensional array and matrix

import seaborn as sns # use for high-level interface for drawing attractive and informative statistical graphics 
import matplotlib.pyplot as plt # It provides an object-oriented API for embedding plots into applications
%matplotlib inline 
# It sets the backend of matplotlib to the 'inline' backend:
import plotly.express as px
import time # calculate time 

from sklearn.linear_model import LogisticRegression # algo use to predict good or bad
from sklearn.naive_bayes import MultinomialNB # nlp algo use to predict good or bad
from sklearn.model_selection import train_test_split # spliting the data between feature and target
from sklearn.metrics import classification_report # gives whole report about metrics (e.g, recall,precision,f1_score,c_m)
from sklearn.metrics import confusion_matrix # gives info about actual and predict
from nltk.tokenize import RegexpTokenizer # regexp tokenizers use to split words from text  
from nltk.stem.snowball import SnowballStemmer # stemmes words
from sklearn.feature_extraction.text import CountVectorizer # create sparse matrix of words using regexptokenizes  
from sklearn.pipeline import make_pipeline # use for combining all prerocessors techniuqes and algos

from PIL import Image # getting images in notebook
from wordcloud import WordCloud, STOPWORDS, ImageColorGenerator# creates words colud
from bs4 import BeautifulSoup # use for scraping the data from website
from selenium import webdriver # use for automation chrome 
import networkx as nx # for the creation, manipulation, and study of the structure, dynamics, and functions of complex networks.

import pickle# use to dump model 

import warnings # ignores pink warnings 
warnings.filterwarnings('ignore')


# %%
# Loading the dataset
phish_data = pd.read_csv('phishing_site_urls.csv')

# %%
phish_data.head()

# %%
phish_data.tail()

# %%
phish_data.info()

# %%
phish_data.dtypes



# %%
phish_data.isnull().sum() 

# %%
label_counts = pd.DataFrame(phish_data.status.value_counts())


# %%
print(phish_data.columns)

# %%
import pandas as pd
import plotly.express as px

# Assuming phish_data is in a CSV file, load it first
phish_data = pd.read_csv("phishing_site_urls.csv")

# Proceed with the code as before
label_counts = pd.DataFrame(phish_data['status'].value_counts()).reset_index()
label_counts.columns = ['status', 'count']  # Rename columns for easier access

# Visualizing the target column
fig = px.bar(label_counts, x='status', y='count')
fig.show()


# %%
tokenizer = RegexpTokenizer(r'[A-Za-z]+')

# %%
print(phish_data.columns)

phish_data['url'][0]


!pip install transformers

from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained('bert-base-uncased')
tokens = tokenizer.tokenize(phish_data['URL'][0])  
print(tokens)


# %%
print('Getting words tokenized ...')
t0= time.perf_counter()
phish_data['text_tokenized'] = phish_data.URL.map(lambda t: tokenizer.tokenize(t)) # doing with all rows
t1 = time.perf_counter() - t0
print('Time taken',t1 ,'sec')

# %%
phish_data.sample(5)

# %%
stemmer = SnowballStemmer("english")

# %%
print('Getting words stemmed ...')
t0= time.perf_counter()
phish_data['text_stemmed'] = phish_data['text_tokenized'].map(lambda l: [stemmer.stem(word) for word in l])
t1= time.perf_counter() - t0
print('Time taken',t1 ,'sec')

# %%
phish_data.sample(5)

# %%
print('Getting joiningwords ...')
t0= time.perf_counter()
phish_data['text_sent'] = phish_data['text_stemmed'].map(lambda l: ' '.join(l))
t1= time.perf_counter() - t0
print('Time taken',t1 ,'sec')

# %%
phish_data.sample(5)

# %%
#sliceing classes
bad_sites = phish_data[phish_data.Label == 'bad']
good_sites = phish_data[phish_data.Label == 'good']

# %%
bad_sites.head()

# %%
good_sites.head()

# %%
def plot_wordcloud(text, mask=None, max_words=400, max_font_size=120, figure_size=(24.0,16.0), 
                   title = None, title_size=40, image_color=False):
    stopwords = set(STOPWORDS)
    more_stopwords = {'com','http'}
    stopwords = stopwords.union(more_stopwords)

    wordcloud = WordCloud(background_color='white',
                    stopwords = stopwords,
                    max_words = max_words,
                    max_font_size = max_font_size, 
                    random_state = 42,
                    mask = mask)
    wordcloud.generate(text)
    plt.figure(figsize=figure_size)
    if image_color:
        image_colors = ImageColorGenerator(mask);
        plt.imshow(wordcloud.recolor(color_func=image_colors), interpolation="bilinear");
        plt.title(title, fontdict={'size': title_size,  
                                  'verticalalignment': 'bottom'})
    else:
        plt.imshow(wordcloud);
        plt.title(title, fontdict={'size': title_size, 'color': 'green', 
                                  'verticalalignment': 'bottom'})
    plt.axis('off');
    plt.tight_layout()  
d = 'C:\\Users\\Sheetal Gupta\\spam_mail\\'


# %%
data = good_sites.text_sent
data.reset_index(drop=True, inplace=True)

# %%
common_text = str(data)
common_mask = np.array(Image.open(d+'star.png'))
plot_wordcloud(common_text, common_mask, max_words=400, max_font_size=120, 
               title = 'Most common words use in good urls', title_size=15)

# %%
import os

file_path = 'star.png'  # Replace this with the path to your file
directory = os.path.dirname(os.path.abspath(file_path))
print("Directory of the file:", directory)

# %%
data = bad_sites.text_sent
data.reset_index(drop=True, inplace=True)

# %%
common_text = str(data)
common_mask = np.array(Image.open(d+'comment.png'))
plot_wordcloud(common_text, common_mask, max_words=400, max_font_size=120, 
               title = 'Most common words use in bad urls', title_size=15)


# %%
#create cv object
cv = CountVectorizer()

# %%
help(CountVectorizer())

# %%
feature = cv.fit_transform(phish_data.text_sent) #transform all text which we tokenize and stemed

# %%
feature[:5].toarray() # convert sparse matrix into array to print transformed features

# %%
trainX, testX, trainY, testY = train_test_split(feature, phish_data.Label)

# %%
# create lr object
lr = LogisticRegression()

# %%
lr.fit(trainX,trainY)

# %%
lr.score(testX,testY)

# %%
Scores_ml = {}
Scores_ml['Logistic Regression'] = np.round(lr.score(testX,testY),2)

# %%
print('Training Accuracy :',lr.score(trainX,trainY))
print('Testing Accuracy :',lr.score(testX,testY))
con_mat = pd.DataFrame(confusion_matrix(lr.predict(testX), testY),
            columns = ['Predicted:Bad', 'Predicted:Good'],
            index = ['Actual:Bad', 'Actual:Good'])


print('\nCLASSIFICATION REPORT\n')
print(classification_report(lr.predict(testX), testY,
                            target_names =['Bad','Good']))

print('\nCONFUSION MATRIX')
plt.figure(figsize= (6,4))
sns.heatmap(con_mat, annot = True,fmt='d',cmap="YlGnBu")

# %%
# create mnb object
mnb = MultinomialNB()

# %%
mnb.fit(trainX,trainY)

# %%
mnb.score(testX,testY)

# %%
Scores_ml['MultinomialNB'] = np.round(mnb.score(testX,testY),2)

# %%
Scores_ml['MultinomialNB'] = np.round(mnb.score(testX,testY),2)

# %%
print('Training Accuracy :',mnb.score(trainX,trainY))
print('Testing Accuracy :',mnb.score(testX,testY))
con_mat = pd.DataFrame(confusion_matrix(mnb.predict(testX), testY),
            columns = ['Predicted:Bad', 'Predicted:Good'],
            index = ['Actual:Bad', 'Actual:Good'])


print('\nCLASSIFICATION REPORT\n')
print(classification_report(mnb.predict(testX), testY,
                            target_names =['Bad','Good']))

print('\nCONFUSION MATRIX')
plt.figure(figsize= (6,4))
sns.heatmap(con_mat, annot = True,fmt='d',cmap="YlGnBu")

# %%
acc = pd.DataFrame.from_dict(Scores_ml,orient = 'index',columns=['Accuracy'])
sns.set_style('darkgrid')

sns.barplot(acc.index,acc.Accuracy)

# %%
pipeline_ls = make_pipeline(CountVectorizer(tokenizer = RegexpTokenizer(r'[A-Za-z]+').tokenize,stop_words='english'), LogisticRegression())
##(r'\b(?:http|ftp)s?://\S*\w|\w+|[^\w\s]+') ([a-zA-Z]+)([0-9]+)  -- these tolenizers giving me low accuray

# %%
trainX, testX, trainY, testY = train_test_split(phish_data.URL, phish_data.Label)

# %%
pipeline_ls.fit(trainX,trainY)

# %%
pipeline_ls.score(testX,testY)

# %%
print('Training Accuracy :',pipeline_ls.score(trainX,trainY))
print('Testing Accuracy :',pipeline_ls.score(testX,testY))
con_mat = pd.DataFrame(confusion_matrix(pipeline_ls.predict(testX), testY),
            columns = ['Predicted:Bad', 'Predicted:Good'],
            index = ['Actual:Bad', 'Actual:Good'])


print('\nCLASSIFICATION REPORT\n')
print(classification_report(pipeline_ls.predict(testX), testY,
                            target_names =['Bad','Good']))

print('\nCONFUSION MATRIX')
plt.figure(figsize= (6,4))
sns.heatmap(con_mat, annot = True,fmt='d',cmap="YlGnBu")

# %%
pickle.dump(pipeline_ls,open('phishing.pkl','wb'))

# %%
loaded_model = pickle.load(open('phishing.pkl', 'rb'))
result = loaded_model.score(testX,testY)
print(result)

# %%
#ye chatgpt ka he 
import pickle

# Assuming pipeline_ls is your trained model pipeline
pickle.dump(pipeline_ls, open('phishing.pkl', 'wb'))

# Load the model from the pickle file
loaded_pipeline = pickle.load(open('phishing.pkl', 'rb'))

# Evaluate the loaded model on the test data
result = loaded_pipeline.score(testX, testY)
print(result)


# %%
predict_bad = ['https://chat.openai.com/']
predict_good = ['youtube.com/','youtube.com/watch?v=qI0TQJI3vdU','retailhellunderground.com/','restorevisioncenters.com/html/technology.html']
loaded_model = pickle.load(open('phishing.pkl', 'rb'))
#predict_bad = vectorizers.transform(predict_bad)
#predict_good = vectorizer.transform(predict_good)
result = loaded_model.predict(predict_bad)
result2 = loaded_model.predict(predict_good)
print(result)
print("--"*30)
print(result2)

# %%
# ye wala bhi chatgpt ka he 
from urllib.parse import urlparse
from sklearn.feature_extraction.text import CountVectorizer
import pickle

def preprocess_url(url):
    try:
        parsed_url = urlparse(url)
        # Extract relevant components
        components = [parsed_url.scheme, parsed_url.netloc, parsed_url.path, parsed_url.params, parsed_url.query, parsed_url.fragment]
        # Normalize and concatenate components
        normalized_url = ' '.join(component.lower() for component in components if component)
        return normalized_url
    except:
        # If URL parsing fails, return a placeholder
        return "invalid_url"

# Load the model from the pickle file
loaded_model = pickle.load(open('phishing.pkl', 'rb'))

# Example URLs
predict_bad = ['https://chat.openai.com/', 'invalid url', 'ftp://malicious.com']
predict_good = ['youtube.com/', 'youtube.com/watch?v=qI0TQJI3vdU', 'retailhellunderground.com/', 'restorevisioncenters.com/html/technology.html']

# Preprocess URLs
preprocessed_predict_bad = [preprocess_url(url) for url in predict_bad]
preprocessed_predict_good = [preprocess_url(url) for url in predict_good]

# Join preprocessed URLs into strings
preprocessed_predict_bad_str = [' '.join(preprocessed_predict_bad)]
preprocessed_predict_good_str = [' '.join(preprocessed_predict_good)]

# Vectorize preprocessed URLs
vectorizer = CountVectorizer()
X_predict_bad = vectorizer.fit_transform(preprocessed_predict_bad_str)
X_predict_good = vectorizer.transform(preprocessed_predict_good_str)

# Predict whether the URLs are bad or good
predictions_bad = loaded_model.predict(X_predict_bad)
predictions_good = loaded_model.predict(X_predict_good)

# Print the predictions
print("Predictions for bad URLs:", predictions_bad)
print("Predictions for good URLs:", predictions_good)




# Now X_predict_bad and X_predict_good contain the preprocessed and vectorized URL data



# Now X_predict_bad and X_predict_good contain the preprocessed and vectorized URL data


# %%
# ------------------------------------------------>>>>>OR YAHI SAHI HE ! U ARE SO ....HARDWORKING GIRL


'''
https://www.wikipedia.org/
https://www.amazon.com/

Malicious URLs:
http://secure-account-login.com/
https://yourbank-login.com/

'''
import pickle

predict_bad = ['http://sjcem.edu.in']
predict_good = ['https://chat.openai.com/']

# Load the model from the pickle file
loaded_model = pickle.load(open('phishing.pkl', 'rb'))

# Predict whether the URLs are bad or good
results_bad = loaded_model.predict(predict_bad)
results_good = loaded_model.predict(predict_good)

# Print the predictions
print("Predictions for predict_bad:", results_bad)
print("--" * 30)
print("Predictions for predict_good:", results_good)


# %%


# %%



