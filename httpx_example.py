import time
import asyncio
import httpx

async def get_pokemon(client: httpx.AsyncClient):
    url = "https://pokeapi.co/api/v2/pokemon?limit=100"
    pogeymons = []
    while url:
        response = await client.get(url)
        response.raise_for_status()
        data = response.json()
        pogeymons.extend(data.get('results', []))
        url = data.get('next')
    return pogeymons

async def main():
    start_time = time.perf_counter()
    async with httpx.AsyncClient() as client:
        total_pokemon = await get_pokemon(client)
        print(f"Total Pokemon: {len(total_pokemon)}")
        print(total_pokemon[:10])
    end_time = time.perf_counter()
    print(f"Took: {end_time - start_time:.2f} seconds")

if __name__ == "__main__":
    asyncio.run(main())
