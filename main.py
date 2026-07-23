import asyncio
from pipeline.googlescraper import GoogleMapsScraper


async def main():

    await GoogleMapsScraper("Dentist Miami Florida USA").scrape()
    


if __name__ == "__main__":
    asyncio.run(main())