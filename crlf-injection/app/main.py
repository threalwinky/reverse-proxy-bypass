from flask import *

app = Flask(__name__)

@app.get('/')
def home():
    return "Hello world"

app.run('0.0.0.0', 5000, debug=True)