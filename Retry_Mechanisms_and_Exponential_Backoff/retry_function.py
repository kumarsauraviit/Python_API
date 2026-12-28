import requests
import time
import random

def make_api_request(url, max_retries=3):

    for attempt in range(max_retries):

        try:
            response = requests.get(url, timeout=5)

            response.raise_for_status()

            return response.json()

        except requests.exceptions.RequestException as e:

            print("Request failed:", e)

            if attempt == max_retries - 1:
                print("Maximum retries reached")
                return None

            delay = min(2 ** attempt, 10)

            jitter = random.uniform(0, 1)

            time.sleep(delay + jitter)


url = "https://api.github.com/users/octocat"

data = make_api_request(url)

if data:
    print(data["login"])