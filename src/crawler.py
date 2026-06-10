from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup


class WebsiteCrawler:

    IMPORTANT_KEYWORDS = [
        "about",
        "service",
        "product",
        "contact",
        "solution",
        "company"
    ]

    def get_relevant_links(self, url: str):

        response = requests.get(url)

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        links = []

        for tag in soup.find_all("a", href=True):

            href = tag["href"]

            full_url = urljoin(url, href)

            if any(
                keyword in full_url.lower()
                for keyword in self.IMPORTANT_KEYWORDS
            ):
                links.append(full_url)

        return list(set(links))