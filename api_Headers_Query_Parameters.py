import requests
# We'll cover three things:
# 1. Query Parameters
# 2. Request Headers
# 3. Request Body


## Query Parameters
url = "https://jsonplaceholder.typicode.com/posts"
params={
    "userId":1
}
response=requests.get(url,params=params)
print(response.json())
print(response.url)

## Request Headers
headers = {
    "Accept": "application/json",
    "User-Agent": "MyPythonApplication"
}
response = requests.get(
    url,
    headers=headers,
    timeout=5
)
response.raise_for_status()

print(response.json())


## Request Body

user_data = {
    "name": "Saurav",
    "email": "saurav@gmail.com",
    "age": 23
}

##
response = requests.post(
    url,
    json=user_data
)

## All combine 
params={
    "userId":1
}
headers={
    "Accept":"application/json"
}
post_data={
    "title":"Learning Python APIs",
    "body":"Learning API intergration and error handling",
    "userId":1
}
try:
    response = requests.post(
        url,
        params=params,
        headers=headers,
        json=post_data,
        timeout=5
    )
    
    response.raise_for_status()

    data = response.json()

    print("Status:", response.status_code)
    print("Created Post ID:", data["id"])
    print("Title:", data["title"])

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.ConnectionError:
    print("Connection failed")

except requests.exceptions.HTTPError as e:
    print("HTTP error:", e)

except requests.exceptions.RequestException as e:
    print("Request failed:", e)