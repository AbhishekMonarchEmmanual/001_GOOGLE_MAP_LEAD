import asyncio

from pipeline.googlescraper import GoogleMapsScraper


async def main():
    await asyncio.gather(
        GoogleMapsScraper('Gym Seattle Washington USA').scrape(),
        GoogleMapsScraper('Italian Restaurant Boston Massachusetts USA').scrape(),
        GoogleMapsScraper('Hotels Las Vegas Nevada USA').scrape()
    )


if __name__ == "__main__":
    asyncio.run(main())