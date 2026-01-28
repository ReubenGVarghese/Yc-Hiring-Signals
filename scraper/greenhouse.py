import requests

def scrape_greenhouse(url):
    if not url.endswith(".json"):
        url = url.rstrip("/") + ".json"

    res = requests.get(url, timeout=10)
    res.raise_for_status()
    data = res.json()

    jobs = []
    for job in data.get("jobs", []):
        jobs.append({
            "title": job["title"],
            "location": job["location"]["name"],
            "department": job.get("department", {}).get("name", "Unknown")
        })

    return jobs
