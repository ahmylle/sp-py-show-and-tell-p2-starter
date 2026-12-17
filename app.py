from flask import Flask, render_template 

app = Flask(__name__)

# TODO: Add a route for the index template:
@app.route("/")
def index():
        if "name" in   requests.args:
        

# TODO: Add a route for Ms. Paulino's template:
         return render_template("index.html")
def get (
    key :str, default:str
):

