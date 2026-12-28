from api_basics import response
import requests
url="https://api.github.com/users/octocat"
for i in range(5):
    response=requests.get(url)
    print(response.status_code)

# Each independent requests.get() call doesn't
# automatically reuse a connection from the previous top-level call.
session=requests.Session()
for i in range(5):
    response=session.get(url)
    print(response.json())

session.close()
