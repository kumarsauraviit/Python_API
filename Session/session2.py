from api_basics import response
import requests
url1="https://api.github.com/users/octocat"
url2="https://api.github.com/users/kumarsauraviit"


# Each independent requests.get() call doesn't
# automatically reuse a connection from the previous top-level call.
session=requests.Session()
session.headers.update(
    {
        "Accept":"application/json",
        "Authorization":"Bearer YOUR_API_KEY"
    })
response1=session.get(url1)
response2=session.get(url2)

session.close()
