import os   #for accessing env vars
from sqlite3.dbapi2 import paramstyle

import requests #for making http requests to the https://www.linkedin.com/in/yahyasbini/
from dotenv import load_dotenv #for loading env vars
from sqlite3.dbapi2 import paramstyle

load_dotenv()

def scrape_linkedin_profile(linkedin_profile_url: str ,mock: bool =True):
        """
            Scrape information from linkedIn profile,
            manually scrape the information from linkedIn profile
        """

        if mock:
            linkedin_profile_url = "https://gist.githubusercontent.com/YahyaSbini/94d9e5583aa1ef99ee3b944e5107373d/raw/b1fe409a0790ea00a6dce97b8597585ac97fc60c/yahya-test"
            response = requests.get(
                linkedin_profile_url,
                timeout=10
            )
        else:
            api_endpoint = "https://www.scrapin.io/"
            params = {
                "apikey": os.getenv("LINKEDIN_API_KEY"),
                "linkedinUrl": linkedin_profile_url,
            }
            response = requests.get(
                api_endpoint,
                params = params,
                timeout =10,
            )

        return response.json()


if __name__ == "__main__":
    print(
        scrape_linkedin_profile(
            linkedin_profile_url="https://www.linkedin.com/in/yahya-test",
        )

    )








