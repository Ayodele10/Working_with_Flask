#INTEGRATING HTML FILES TO OUR APP

#Importing dependencies
from flask import Flask, render_template  


#create a flask app
app = Flask(__name__)

@app.route("/")
def welcome():
    return "<html><H1> Welcome to the Home page <H1></html> "


@app.route('/index')
def index():
    return render_template('index.html')  


@app.route('/about')
def about():
    return render_template('about.html')


if __name__ == "__main__":
    app.run(debug = True)