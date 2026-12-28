import requests
import time
url="https://api.github.com/users/octocat"
max_retries=3

for attempt in range(max_retries):
    try:
        response=requests.get(url,timeout=5)
        response.raise_for_status()
        data=response.json()
        print(data["login"])
        break
    except requests.exceptions.RequestException as e:
        print("Request failed",e)
        if attempt==max_retries-1:
            print("Maximum retries reached")
        else:
            print("Retrying...")
            time.sleep(2)