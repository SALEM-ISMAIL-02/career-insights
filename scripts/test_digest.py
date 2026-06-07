import json
import urllib.request
import urllib.error

body = {
    "$schema": "https://freecv.org/schema/cv/v1.json",
    "basics": {
        "name": "ISMAIL SALEM",
        "label": None,
        "email": "ismail.salem.isitc@gmail.com",
        "phone": "+216 50 171 751",
        "image": None,
        "summary": None,
        "location": "Monastir, Benanne",
        "url": None,
        "profiles": []
    },
    "work": [
        {
            "company": "Xmall",
            "position": "Mobile Developer / Full-Stack Developer (PFE)",
            "location": None,
            "startDate": "2023-02",
            "endDate": "2023-06",
            "current": False,
            "summary": None,
            "highlights": []
        },
        {
            "company": "EasyBank",
            "position": "Backend Developer / Video Editor",
            "location": None,
            "startDate": "2023-11",
            "endDate": "2025-06",
            "current": False,
            "summary": None,
            "highlights": []
        }
    ],
    "education": [
        {
            "institution": "ISITCOM, Hammem Sousse",
            "degree": "Degree in Computer Science & Multimedia",
            "field": "",
            "startDate": "2022-09",
            "endDate": "2024-07",
            "score": None,
            "summary": None,
            "highlights": []
        },
        {
            "institution": "EPI, Sahloul",
            "degree": "Degree in Software Engineering",
            "field": "",
            "startDate": "2024-09",
            "endDate": "2027-07",
            "score": None,
            "summary": None,
            "highlights": []
        },
        {
            "institution": "Lycée Sayada",
            "degree": "Baccalaureate in Computer Science",
            "field": "",
            "startDate": "2021",
            "endDate": None,
            "score": None,
            "summary": None,
            "highlights": []
        }
    ],
    "skills": [
        "Angular",
        "SpringBoot",
        "DotNet",
        "FastApi",
        "NestJS",
        "Symfony",
        "Flutter"
    ],
    "languages": [
        {"language": "Arabic– Native", "fluency": ""},
        {"language": "French – Intermediate (B1)", "fluency": ""},
        {"language": "English – Advanced (C1)", "fluency": ""}
    ],
    "projects": [],
    "certificates": [
        {"name": "Responsive Web Design – FreeCodeCamp", "issuer": "", "date": "2022-12", "url": None},
        {"name": "Introduction to Git – DataCamp", "issuer": "", "date": "2022-11", "url": None},
        {"name": "Foundations of Probability in Python – DataCamp", "issuer": "", "date": "2022-06", "url": None}
    ],
    "references": [],
    "referencesMode": None,
    "publications": [],
    "awards": [],
    "interests": [],
    "volunteer": [],
    "meta": {
        "version": "1.2",
        "canonical": "https://cv-analyser.local/extracted",
        "lastModified": "2026-06-06",
        "generator": "cv_analyser"
    }
}

data = json.dumps(body).encode('utf-8')
req = urllib.request.Request(
    'http://127.0.0.1:8001/api/v1/personalized-digest',
    data=data,
    headers={'Content-Type': 'application/json'}
)
try:
    resp = urllib.request.urlopen(req)
    print('Status:', resp.status)
    print('Response:', json.dumps(json.loads(resp.read()), indent=2))
except urllib.error.HTTPError as e:
    print('Error Status:', e.code)
    print('Error Body:', e.read().decode())
except Exception as e:
    print('Error:', e)