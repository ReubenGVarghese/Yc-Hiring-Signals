import requests
from bs4 import BeautifulSoup

def scrape_generic(url):
    html = requests.get(url, timeout=10).text
    soup = BeautifulSoup(html, "html.parser")

    jobs = []
    for tag in soup.find_all("a"):
        text = tag.get_text(strip=True)
        if len(text) > 10:
            jobs.append({
                "title": text,
                "location": "Unknown",
                "department": "Unknown"
            })

    return jobs
