from crawler import WebsiteCrawler
from scraper import WebsiteScraper
from brochure_generator import BrochureGenerator

from pathlib import Path


def save_output(content: str) -> None:
    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "brochure.md"

    output_file.write_text(
        content,
        encoding="utf-8"
    )


def main():

    url = input("Enter website URL: ").strip()

    crawler = WebsiteCrawler()
    scraper = WebsiteScraper()
    generator = BrochureGenerator()

    print("\nFinding important pages...")

    links = crawler.get_relevant_links(url)

    if not links:
        print("No relevant links found.")
        return

    print(f"Found {len(links)} pages")

    all_content = ""

    for link in links[:5]:

        print(f"Scraping: {link}")

        page_content = scraper.scrape_page(link)

        all_content += page_content
        all_content += "\n\n"

    print("\nGenerating brochure...")

    brochure = generator.generate(all_content)

    save_output(brochure)

    print("\nBrochure saved to outputs/brochure.md")


if __name__ == "__main__":
    main()