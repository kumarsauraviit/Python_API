import requests
url="https://jsonplaceholder.typicode.com/users/1"
try:
    response=requests.get(url,timeout=5)
    response.raise_for_status()
    data=response.json()
    print(data["name"])

except requests.exceptions.Timeout:
    print("Request takes too much time")
except requests.exceptions.ConnectionError:
    print("Unable to connect to the Server")
except requests.exceptions.HTTPError as e:
    print("HTTP error occured:",e)
except requests.exceptions.RequestException as e:
    print("Something went wrong:", e)