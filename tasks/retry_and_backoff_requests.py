
import requests
import time

max_retries = 3
base_delay = 1

def get_github_user(username: str):

    for retry in range(max_retries):

        try:
            url = f"https://api.github.com/users/{username}"

            response = requests.get(url, timeout=5)

            response.raise_for_status()

            user = response.json()

            return user

        except requests.exceptions.HTTPError as e:

            # Don't retry permanent client errors
            if response.status_code not in [500, 502, 503]:
                print("Non-retryable HTTP error:", e)
                return None

            print("Temporary server error:", e)

        except (
            requests.exceptions.Timeout,
            requests.exceptions.ConnectionError
        ) as e:

            print("Temporary network error:", e)

        except requests.exceptions.RequestException as e:
            print("Request failed:", e)
            return None

        # Common retry logic
        if retry == max_retries - 1:
            print("Maximum retry limit reached")
            return None

        delay = base_delay * (2 ** retry)

        print(f"Retrying after {delay} seconds...")

        time.sleep(delay)


user = get_github_user("octocat")

if user:
    print("Username:", user["login"])
    print("Followers:", user["followers"])
