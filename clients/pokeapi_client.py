import httpx
from fastapi import HTTPException

async def get_pokemon_stats(pokemon_name: str) -> dict:
    url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_name.lower()}"
    
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        
    if response.status_code == 404:
        raise HTTPException(status_code=404, detail=f"Pokémon '{pokemon_name}' no encontrado en la PokéAPI.")
    elif response.status_code != 200:
        raise HTTPException(status_code=502, detail="Error de comunicación con la PokéAPI externa.")
        
    data = response.json()
    
    stats_raw = {stat['stat']['name']: stat['base_stat'] for stat in data['stats']}
    
    mapped_stats = {
        "hp": stats_raw.get("hp", 0),
        "attack": stats_raw.get("attack", 0),
        "defense": stats_raw.get("defense", 0),
        "speed": stats_raw.get("speed", 0)
    }
    
    return mapped_stats