from logging import raiseExceptions
import os
import requests
from dotenv import load_dotenv
from flask import Flask,redirect,session,request,abort
from urllib.parse import urlencode

import secrets
load_dotenv()

app = Flask(__name__)

GITHUB_CLIENT_ID = os.getenv("GITHUB_CLIENT_ID")
GITHUB_CLIENT_SECRET = os.getenv("GITHUB_CLIENT_SECRET")
app.secret_key=os.getenv("FLASK_SECRET_KEY")
if GITHUB_CLIENT_ID and GITHUB_CLIENT_SECRET:
    print("GitHub OAuth credentials loaded successfully")
else:
    print("GitHub OAuth credentials missing")


GITHUB_AUTHORIZATION="https://github.com/login/oauth/authorize"
URL="https://github.com/login/oauth/access_token"

@app.route("/")
def index():
    return redirect("/login")

@app.route("/login")
def login():
    state=secrets.token_urlsafe(32)
    session["oauth_state"]=state
    data = {
        "client_id": GITHUB_CLIENT_ID,
        "redirect_uri": "http://localhost:5000/callback",
        "scope": "read:user",
        "state": state
    }
    query_string=urlencode(data)
    authorization_url=GITHUB_AUTHORIZATION + "?" + query_string
    return redirect(authorization_url)
    

@app.route("/callback")
def callback():
    returned_state=request.args.get("state")
    flask_state=session.pop("oauth_state",None)
    if flask_state!=returned_state:
        abort(403, description="You are not authorized to access this resource.")
    authorization_code=request.args.get("code")
    data = {
    "client_id": GITHUB_CLIENT_ID,
    "client_secret": GITHUB_CLIENT_SECRET,
    "code": authorization_code,
    "redirect_uri": "http://localhost:5000/callback"
}
    try:

        response=requests.post(url=URL,data=data, headers={"Accept": "application/json"},timeout=5)
        response.raise_for_status()
        received_data=response.json()
        access_token=received_data["access_token"]
        print("Access token received sucessfully")
    
    except requests.exceptions.Timeout:
        print("Request takes too much time")
    except requests.exceptions.ConnectTimeout:
        print("Connection timeout")
    except requests.exceptions.HTTPError as e:
        print("HTTp Error",e)

    

    

if __name__ == "__main__":
    app.run(debug=True)