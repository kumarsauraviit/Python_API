import requests
url = "https://api.github.com/users/nonexistentuser123456789"
try:
    response=requests.get(url,timeout=5)
    response.raise_for_status()
    print(response.json())

except requests.exceptions.HTTPError:
    if response.status_code == 404:
        print("User not found")

    elif response.status_code == 401:
        print("Authentication failed")

    elif response.status_code == 403:
        print("Access forbidden or rate limit exceeded")

    elif response.status_code >= 500:
        print("Server-side problem")

    else:
        print("HTTP error:", response.status_code)

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.ConnectionError:
    print("Connection failed")

except requests.exceptions.RequestException as e:
    print("Request failed:", e)