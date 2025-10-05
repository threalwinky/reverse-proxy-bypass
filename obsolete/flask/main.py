from flask import *

app = Flask(__name__)

@app.get('/')
def home():
    return "Hello world from flask"

@app.get('/admin')
def admin():
    return "Oh how you got there"

app.run('0.0.0.0', 5000, debug=True)