from Retry_Mechanisms_and_Exponential_Backoff.retry_mechanism import max_retries
import requests
import time
import random
url="https://api.github.com/users/octocat"
max_retries=5
base_delay=1
for attempt in range(max_retries):
    try:
        response=requests.get(url,timeout=5)
        response.raise_for_status()
        data=response.json()
        print("Username:",data["login"])
        break
    except requests.exceptions.RequestException as e:
        print("Request failed",e)
        if attempt==max_retries-1:
            print("Maximum retires reached")
            break
        delay=base_delay*(2**attempt)
        jitter=random.uniform(0,1)
        print(f"Retrying after {delay} seconds")

        time.sleep(delay+jitter)