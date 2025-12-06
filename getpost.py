#INTEGRATING HTTP REQUESTS

#Importing dependencies
from flask import Flask, render_template, request 


#create a flask app
app = Flask(__name__)

@app.route("/")
def welcome():
    return "<html><H1> Welcome to the Home page <H1></html> "


@app.route('/index', methods= ['GET']) #By default, the methods is always a GET request 
def index():
    return render_template('index.html')  


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/form', methods = ['GET', 'POST'])
def form():
    if request.method == 'POST':
        name = request.form['name']
        return f'Hello {name}!'
    return render_template('form.html') 



@app.route('/submit', methods = ['GET', 'POST']) # The route too go to after the 'submit' action 
def submit():
    if request.method == 'POST':
        name = request.form['name']
        return f'Hello {name}!'
    return render_template('form.html')



if __name__ == "__main__":
    app.run(debug = True)