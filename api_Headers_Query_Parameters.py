import requests
# We'll cover three things:
# 1. Query Parameters
# 2. Request Headers
# 3. Request Body
url = "https://jsonplaceholder.typicode.com/posts"
params={
    "userId":1
}
response=requests.get(url,params=params)
print(response.json())
print(response.url)