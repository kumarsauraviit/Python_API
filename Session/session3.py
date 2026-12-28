import requests
with requests.Session as session:
    session.headers.update({
        "Accept":"application/json"
    }
    )
    response=session.get(
       "https://api.github.com/users/octocat",
        timeout=5
    )
    response.raise_for_status()
    print(response.json())

## When the with block finishes, the Session is automatically closed.