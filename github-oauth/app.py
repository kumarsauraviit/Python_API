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

access_token=""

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

    returned_state = request.args.get("state")
    flask_state = session.pop("oauth_state", None)

    if not flask_state or flask_state != returned_state:
        abort(403, description="Invalid OAuth state")

    authorization_code = request.args.get("code")

    if not authorization_code:
        abort(400, description="Authorization code missing")

    data = {
        "client_id": GITHUB_CLIENT_ID,
        "client_secret": GITHUB_CLIENT_SECRET,
        "code": authorization_code,
        "redirect_uri": "http://localhost:5000/callback"
    }

    URL = "https://github.com/login/oauth/access_token"

    try:
        response = requests.post(
            URL,
            data=data,
            headers={"Accept": "application/json"},
            timeout=10
        )

        response.raise_for_status()

        received_data = response.json()

        access_token = received_data.get("access_token")

        if not access_token:
            return "Access token not received", 400

        print("Access token received successfully")
        headers = {
    "Authorization": f"Bearer {access_token}",
    "Accept": "application/vnd.github+json"
}

        user_response = requests.get(
            "https://api.github.com/user",
            headers=headers,
            timeout=10
        )

        user_response.raise_for_status()

        user = user_response.json()

        return {
            "username": user["login"],
            "github_id": user["id"],
            "profile": user["html_url"]
        }
        

    except requests.exceptions.Timeout:
        return "GitHub token request timed out", 504

    except requests.exceptions.ConnectionError:
        return "Unable to connect to GitHub", 503

    except requests.exceptions.HTTPError:
        return "GitHub returned an HTTP error", 502

    except requests.exceptions.RequestException:
        return "Token request failed", 502

    except ValueError:
        return "Invalid JSON response from GitHub", 502

    
    
if __name__ == "__main__":
    app.run(debug=True)

