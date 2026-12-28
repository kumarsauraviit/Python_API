import requests
url="https://jsonplaceholder.typicode.com/users"

user_data={
    "name":"Saurav",
    "email":"saurav@gmail.com",
    "username":"saurav123"
}
try:
    response=requests.post(url,json=user_data,timeout=5)
    response.raise_for_status()
    data=response.json()
    print("Status Code:", response.status_code)
    print("User ID:", data["id"])
    print("Response Data:", data)
except requests.exceptions.Timeout:
    print("Request took too much time")
except requests.exceptions.ConnectionError:
    print("Unable to connect to the server")
except requests.exceptions.HTTPError as e:
    print("HTTP error occurred:", e)

except requests.exceptions.RequestException as e:
    print("Something went wrong:", e)