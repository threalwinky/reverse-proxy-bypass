from flask import *

app = Flask(__name__)

@app.get('/')
def home():
    return "Hello world"

@app.get('/hihi')
def hihi():
    return "hihi"

@app.get('/hihi.png')
def h():
    return "aaaa"

@app.get('/static/image.png\n.png')
def aaaaaaa():
    return "hello"

app.run('0.0.0.0', 5000, debug=True)