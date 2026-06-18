from flask import Flask, render_template, request
from backend import get_gemini_response
from waitress import serve
from pprint import pprint
from pydantic import BaseModel
import json
import os


app = Flask(__name__)


#Pydantic model
class ChatResponse(BaseModel):
    response: str   # we will return a JSON body like {"response": "..."}


@app.get ('/')
@app.get('/index')
def index():
    return render_template('index.html')

@app.get ('/prompt')
def get_prompt():
    prompt = request.args.get('prompt')

    # Check for empty strings or string with only spaces
    # We want the city is not empty. If city is empty, we will default to Los Angeles
    # bool() will return False for empty strings, strings with only spaces, and None. It will return True for all other strings.
    if not bool(prompt.strip()):
        prompt = 'Say something...'
    
    human_readable_response = ChatResponse(response=get_gemini_response(prompt))

    return render_template('post.html', response=human_readable_response)


# The main() below disabled, whenever we want to deploy to cloud.
if __name__ == "__main__":
#     #serve(app, host="0.0.0.0", port=8000)
    app.run()