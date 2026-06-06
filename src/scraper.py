from typing import Dict

import requests
from bs4 import BeautifulSoup


class WebsiteScraper:
    def __init__(self, timeout: int = 10):
        self.timeout = timeout

    def scrape(self, url: str) -> Dict[str, str]:
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
        except Exception as e:
            print(f"Error: {e}")
            return None

        soup = BeautifulSoup(response.text, "html.parser")

        title = soup.title.text.strip() if soup.title else ""

        content = soup.get_text(
            separator=" ",
            strip=True
        )

        return {
            "title": title,
            "content": content[:15000]
        }