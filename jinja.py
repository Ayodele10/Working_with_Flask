# BUILDING URL DYNAMICALLY
# VARIABLE RULE
# JINJA 2 TEMPLATE ENGINE



'''
Jinja 2 template engine

{{ }} expression used to print output in html
{%...%} expression used for conditions, for loops and all
{#...#} espression used for comments 

'''



#Importing dependencies
from flask import Flask, render_template, request, redirect, url_for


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



# @app.route('/submit', methods = ['GET', 'POST']) # The route too go to after the 'submit' action 
# def submit():
#     if request.method == 'POST':
#         name = request.form['name']
#         return f'Hello {name}!'
#     return render_template('form.html')


##Variable Rule
@app.route('/success/<int:score>')
def success(score):
    res = ''
    if score >= 50:
        res = 'PASSED'
    else:
        res = 'FAILED'
 

    return render_template('result.html', results = res)




@app.route('/successres/<int:score>')
def success_res(score):
    res = ''
    if score >= 50:
        res = 'PASSED'
    else:
        res = 'FAILED'

    exp = {'score':score, 'res':res}

    return render_template('result1.html', results = exp)




@app.route('/successif/<int:score>')
def success_ifclear(score):

    return render_template('result.html', results = score)



@app.route('/fail/<int:score>')
def fail(score):
    return render_template('result.html', results = score)





@app.route('/submit', methods = ['GET', 'POST'])
def  submit():
    total_score = 0
    if request.method == 'POST':
        science = float(request.form['science'])
        maths = float(request.form['maths'])
        c = float(request.form['c'])
        data_science = float(request.form['datascience'])

        total_score = (science + maths + c + data_science)/4
    else:
        return render_template('getresult.html')

    return redirect(url_for('success_res', score = total_score))



if __name__ == "__main__":
    app.run(debug = True)