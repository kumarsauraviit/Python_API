from pathlib import Path
import requests

url = "http://127.0.0.1:8000/files/upload"
resume_path = Path(__file__).resolve().parent / "resume.pdf"

with open(resume_path, "rb") as file:

    response = requests.post(
        url,
        files={"file": ("resume.pdf", file, "application/pdf")},
        timeout=30
    )

    response.raise_for_status()

    print(response.json())