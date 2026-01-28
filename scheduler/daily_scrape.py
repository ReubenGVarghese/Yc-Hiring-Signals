import json
from scraper.greenhouse import scrape_greenhouse
from db.storage import init_db, insert_job

def run():
    init_db()

    with open("data/companies.json") as f:
        companies = json.load(f)

    for company in companies:
        print(f"Scraping {company['name']}...")
        jobs = scrape_greenhouse(company["careers_url"])

        for job in jobs:
            insert_job(
                company_id=company["id"],
                title=job["title"],
                location=job["location"],
                department=job["department"]
            )

if __name__ == "__main__":
    run()
