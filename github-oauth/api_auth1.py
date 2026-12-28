import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

headers = {
    "Authorization": f"Bearer {api_key}"
}
print(headers)
# api_key = os.getenv("GROQ_API_KEY")  # None if missing

# api_key = os.environ["GROQ_API_KEY"]  # KeyError if missing