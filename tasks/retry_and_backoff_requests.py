from asyncio import base_events
import requests
import time
max_retries=3
base_delay=1
def get_github_user(username:str):
    for retry in range(max_retries):
        try:
            url=f'https://api.github.com/users/{username}'
            response=requests.get(url,timeout=5)
            response.raise_for_status()
            user=response.json()
            return user
        except requests.exceptions.HTTPError as e:
            if response.status_code==404:
                print("Permament faiure of the Service please retry after few hours")
                return
            print("attempt failed",e)
            if retry==max_retries-1:
                print("maximum retry limit reached")
                return 
            else:
                delay=base_delay*(2**retry)
                time.sleep(delay)
        except requests.exceptions.Timeout:
            if retry==max_retries-1:
                print("maximum retry limit reached")
                return 
            else:
                delay=base_delay*(2**retry)
                time.sleep(delay)

        except requests.exceptions.ConnectionError:
            if retry==max_retries-1:
                print("maximum retry limit reached")
                return 
            else:
                delay=base_delay*(2**retry)
                time.sleep(delay)

user = get_github_user("octocat")

if user:
    print(user["login"])
    print(user["followers"])

   
