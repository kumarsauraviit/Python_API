import requests
url="https://api.github.com/search/users"

params={
    "q":"saurav"
}
headers={
    "Accept":"application/vnd.github+json"
}
try:
    response=requests.get(url,params=params,headers=headers,timeout=5)
    response.raise_for_status()
    data=response.json()
    print(data["total_count"])
    for user in data["items"][:5]:
        print(user["login"])

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.ConnectionError:
    print("Connection failed")

except requests.exceptions.HTTPError as e:
    print("HTTP error:", e)

except requests.exceptions.RequestException as e:
    print("Request failed:", e)
except requests.exceptions.JSONDecodeError as e:
    print("Invalid JSON response:", e)