import requests

def scrape_lever(company):
    url = f"https://api.lever.co/v0/postings/{company}?mode=json"
    res = requests.get(url, timeout=10)
    res.raise_for_status()

    jobs = []
    for job in res.json():
        jobs.append({
            "title": job["text"],
            "location": job["categories"].get("location", "Unknown"),
            "department": job["categories"].get("team", "Unknown")
        })

    return jobs
