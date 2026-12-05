"""Use the asyncio client."""

import asyncio

from pricebell import AsyncPriceBellClient


async def main() -> None:
    async with AsyncPriceBellClient() as client:  # reads PRICEBELL_API_KEY
        response = await client.search_google_shopping(query="airpods pro 2")
        print(response.data)


asyncio.run(main())
