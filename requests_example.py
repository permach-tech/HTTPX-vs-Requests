import time
import requests

def get_pokemon():
    url = "https://pokeapi.co/api/v2/pokemon?limit=100"
    pogeymons = []
    while url:
        response = requests.get(url)
        response.raise_for_status()
        pogeymons.extend(response.json().get('results', []))
        url = response.json().get('next')
    return pogeymons

def main():
    start_time = time.perf_counter()
    print(f"Total Pokemon: {len(get_pokemon())}")
    print(get_pokemon()[:10])
    end_time = time.perf_counter()
    print(f"Took: {end_time - start_time:.2f} seconds")

if __name__ == "__main__":
    main()
