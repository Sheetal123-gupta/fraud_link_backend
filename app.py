from flask import Flask,render_template,request
app=Flask(__name__)
@app.route('/')
def index ():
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

if __name__=="__main__":
            app.run(debug=True,port=5001)