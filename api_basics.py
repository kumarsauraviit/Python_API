import requests

url = "https://jsonplaceholder.typicode.com/users/1"
response=requests.get(url)
print(response.status_code)

print(response.json())
## response.json() convert the JSON response body into Python objects(usually a dictionary or list).
data=response.json()
print(data["name"])
print(data["email"])