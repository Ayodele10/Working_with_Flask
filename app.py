from flask import Flask


#WSGI app
app = Flask(__name__) # Create a Flask application instance 


@app.route("/")
def welcome():
    return 'Welcome to this good FLask Course. This should be an amazing course' 

@app.route("/index")
def index():
    return 'Welcome to the index page'


if __name__ == "__main__":
    app.run(debug = True)