import requests

url = "http://localhost:5000/upload-resume"
with open("resume.pdf","rb") as file:
    response=requests.post(
        url,
        files={
            "resume":("resume.pdf",file,"application/pdf")
        },
        data={
            "candidate_name":"Saurav",
            "job_id":"101"
        },
        timeout=30
    )
    response.raise_for_status()
    print(response.json())