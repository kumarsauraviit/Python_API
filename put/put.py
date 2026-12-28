import requests

try:
    response = requests.patch(
        "https://api.example.com/users/101",
        json={"city": "Delhi"},
        timeout=10
    )

    response.raise_for_status()

    print("Update successful")

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.HTTPError as e:
    print("HTTP error:", e)

except requests.exceptions.ConnectionError:
    print("Connection failed")

except requests.exceptions.RequestException as e:
    print("Request failed:", e)