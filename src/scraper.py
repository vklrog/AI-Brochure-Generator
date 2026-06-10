from typing import Dict

import requests
from bs4 import BeautifulSoup


class WebsiteScraper:
    def __init__(self, timeout: int = 10):
        self.timeout = timeout

    def scrape_page(self, url: str):
        try:
            response = requests.get(
                url,
                timeout=10
            )   
            response.raise_for_status()
            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )
            return soup.get_text(
                separator=" ",
                strip=True
            )
        except Exception:
            return ""