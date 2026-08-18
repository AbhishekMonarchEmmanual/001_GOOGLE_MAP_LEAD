import asyncio

from pipeline.specialgooglescraper import SpecialGoogleMapsScraper



query = "med spa Michigan USA"


async def main():

    scraper = SpecialGoogleMapsScraper(query=query)

    result = await scraper.scrape()

    print(result)


if __name__ == "__main__":
    asyncio.run(main())