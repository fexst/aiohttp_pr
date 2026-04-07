import asyncio

import aiohttp


async def main():
    async with aiohttp.ClientSession() as session:
        # response = await session.post(
        #     "http://127.0.0.1:8080/v1/ads",
        #     json={"heading": "heading_1", "describe": "describe_1", 'owner': 'owner_1'},
        # )
        # print(response.status)
        # print(await response.json())

        # response = await session.get("http://127.0.0.1:8080/v1/ads/1")
        # print(response.status)
        # print(await response.json())
        #
        # response = await session.patch("http://127.0.0.1:8080/v1/ads/1", json={
        #     "heading": "heading_new", "describe": "describe_new"
        # })
        # print(response.status)
        # print(await response.json())
        #
        # response = await session.delete("http://127.0.0.1:8080/v1/ads/1")
        # print(response.status)
        # print(await response.json())

        response = await session.get("http://127.0.0.1:8080/v1/ads/1")
        print(response.status)
        print(await response.json())


asyncio.run(main())
