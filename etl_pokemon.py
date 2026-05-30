import requests
import pandas as pd
import os

def extract_and_transform():
    print("Iniciando extracción de la PokéAPI (Gen 1)...")
    
    fact_stats_data = []
    dim_pokemon_data = []
    types_dict = {}     # {'grass': 1, 'poison': 2}
    abilities_dict = {}
    moves_dict = {}

    bridge_pokemon_type_data = []
    bridge_pokemon_ability_data = []
    bridge_pokemon_move_data = []

    for i in range(1, 152):
        url = f"https://pokeapi.co/api/v2/pokemon/{i}"
        response = requests.get(url)
        
        if response.status_code != 200:
            print(f"Error extrayendo el Pokémon {i}")
            continue
            
        data = response.json()
        
        pokemon_sk = i
        
        dim_pokemon_data.append({
            'pokemon_sk': pokemon_sk,
            'pokedex_id': data['id'],
            'pokemon_name': data['name']
        })
        
        stats = {stat['stat']['name']: stat['base_stat'] for stat in data['stats']}
        fact_stats_data.append({
            'pokemon_sk': pokemon_sk,
            'base_hp': stats.get('hp', 0),
            'base_attack': stats.get('attack', 0),
            'base_defense': stats.get('defense', 0),
            'base_special_attack': stats.get('special-attack', 0),
            'base_special_defense': stats.get('special-defense', 0),
            'base_speed': stats.get('speed', 0)
        })
        
        for t in data['types']:
            type_name = t['type']['name']
            if type_name not in types_dict:
                types_dict[type_name] = len(types_dict) + 1
            bridge_pokemon_type_data.append({
                'pokemon_sk': pokemon_sk,
                'type_sk': types_dict[type_name]
            })
            
        for a in data['abilities']:
            ability_name = a['ability']['name']
            if ability_name not in abilities_dict:
                abilities_dict[ability_name] = len(abilities_dict) + 1
            bridge_pokemon_ability_data.append({
                'pokemon_sk': pokemon_sk,
                'ability_sk': abilities_dict[ability_name],
                'is_hidden': a['is_hidden']
            })
            
        for m in data['moves']:
            move_name = m['move']['name']
            if move_name not in moves_dict:
                moves_dict[move_name] = len(moves_dict) + 1
            bridge_pokemon_move_data.append({
                'pokemon_sk': pokemon_sk,
                'move_sk': moves_dict[move_name]
            })

    print("Extracción completada. Generando DataFrames...")

    dim_type_data = [{'type_sk': v, 'type_name': k} for k, v in types_dict.items()]
    dim_ability_data = [{'ability_sk': v, 'ability_name': k} for k, v in abilities_dict.items()]
    dim_move_data = [{'move_sk': v, 'move_name': k} for k, v in moves_dict.items()]

    dfs = {
        'fact_pokemon_stats': pd.DataFrame(fact_stats_data),
        'dim_pokemon': pd.DataFrame(dim_pokemon_data),
        'dim_type': pd.DataFrame(dim_type_data),
        'dim_ability': pd.DataFrame(dim_ability_data),
        'dim_move': pd.DataFrame(dim_move_data),
        'bridge_pokemon_type': pd.DataFrame(bridge_pokemon_type_data),
        'bridge_pokemon_ability': pd.DataFrame(bridge_pokemon_ability_data),
        'bridge_pokemon_move': pd.DataFrame(bridge_pokemon_move_data)
    }

    output_dir = "data_parquet"
    os.makedirs(output_dir, exist_ok=True)

    print(f"Guardando archivos Parquet en el directorio '{output_dir}'...")
    for table_name, df in dfs.items():
        file_path = os.path.join(output_dir, f"{table_name}.parquet")
        df.to_parquet(file_path, index=False)
        print(f" - {table_name}.parquet guardado. ({len(df)} filas)")

    print("¡Proceso Finalizado Exitosamente!")

if __name__ == "__main__":
    extract_and_transform()