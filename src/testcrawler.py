from crawler import WebsiteCrawler

crawler = WebsiteCrawler()

links = crawler.get_relevant_links(
    "https://openai.com"
)

print(links)