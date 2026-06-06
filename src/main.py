from scraper import WebsiteScraper
from brochure_generator import BrochureGenerator


def main():

    url = input("Enter company URL: ")

    scraper = WebsiteScraper()
    brochure_generator = BrochureGenerator()

    website_data = scraper.scrape(url)

    brochure = brochure_generator.generate(
        website_data["content"]
    )

    print("\n")
    print(brochure)


if __name__ == "__main__":
    main()