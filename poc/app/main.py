from flask import *
import requests

app = Flask(__name__)

@app.get('/')
def home():
    return "Hello world"

@app.get('/param')
def param():
    param = request.args.get('p', 'default')
    if (param == 'under_construction'):
        return 'you have hacked me'
    return 'nah'

@app.get('/admin')
def admin():
    return "Oh how you got there"

@app.get('/admin2')
def admin2():
    return "nice"

SITE_NAME = 'https://google.com/'
@app.get('/proxy', defaults={'path': ''})
@app.route('/proxy/<path:path>')
def proxy(path):
  return requests.get(f'{SITE_NAME}{path}').content


app.run('0.0.0.0', 5000, debug=True)