import duckdb

con = duckdb.connect(database=':memory:')

tablas = [
    'fact_pokemon_stats', 'dim_pokemon', 'dim_type', 'dim_ability', 'dim_move',
    'bridge_pokemon_type', 'bridge_pokemon_ability', 'bridge_pokemon_move'
]

print("Cargando archivos Parquet en memoria...\n")
for tabla in tablas:
    con.execute(f"CREATE VIEW {tabla} AS SELECT * FROM 'data_parquet/{tabla}.parquet'")


query_a = """
SELECT 
    t.type_name AS Tipo,
    AVG(f.base_hp) AS Promedio_HP
FROM fact_pokemon_stats f
JOIN bridge_pokemon_type bpt ON f.pokemon_sk = bpt.pokemon_sk
JOIN dim_type t ON bpt.type_sk = t.type_sk
GROUP BY t.type_name
ORDER BY Promedio_HP DESC
LIMIT 3;
"""

query_b = """
SELECT 
    p.pokemon_name AS Nombre_Pokemon,
    (f.base_hp + f.base_attack + f.base_defense + f.base_special_attack + f.base_special_defense + f.base_speed) AS Total_Stats
FROM dim_pokemon p
JOIN fact_pokemon_stats f ON p.pokemon_sk = f.pokemon_sk
JOIN bridge_pokemon_move bpm ON p.pokemon_sk = bpm.pokemon_sk
JOIN dim_move m ON bpm.move_sk = m.move_sk
JOIN bridge_pokemon_ability bpa ON p.pokemon_sk = bpa.pokemon_sk
JOIN dim_ability a ON bpa.ability_sk = a.ability_sk
WHERE m.move_name = 'earthquake' 
  AND a.ability_name = 'levitate'
ORDER BY Total_Stats DESC;
"""

query_c = """
WITH VelocidadRankeada AS (
    SELECT 
        t.type_name AS Tipo,
        p.pokemon_name AS Nombre_Pokemon,
        f.base_speed AS Velocidad,
        RANK() OVER(PARTITION BY t.type_name ORDER BY f.base_speed DESC) AS rango
    FROM dim_type t
    JOIN bridge_pokemon_type bpt ON t.type_sk = bpt.type_sk
    JOIN dim_pokemon p ON bpt.pokemon_sk = p.pokemon_sk
    JOIN fact_pokemon_stats f ON p.pokemon_sk = f.pokemon_sk
)
SELECT 
    Tipo,
    Nombre_Pokemon,
    Velocidad
FROM VelocidadRankeada
WHERE rango = 1;
"""

query_d = """
SELECT 
    p.pokemon_name AS Nombre_Pokemon
FROM dim_pokemon p
JOIN fact_pokemon_stats f ON p.pokemon_sk = f.pokemon_sk
JOIN bridge_pokemon_move bpm ON p.pokemon_sk = bpm.pokemon_sk
WHERE (f.base_hp + f.base_attack + f.base_defense + f.base_special_attack + f.base_special_defense + f.base_speed) > 400
GROUP BY p.pokemon_sk, p.pokemon_name
HAVING COUNT(DISTINCT bpm.move_sk) > 40;
"""


print("Pregunta A: Top 3 tipos con mayor promedio de HP")
print(con.execute(query_a).fetchdf())
print("\n" + "="*50 + "\n")

print("Pregunta B: Pokémon con 'earthquake' y 'levitate'")
print(con.execute(query_b).fetchdf())
print("\n" + "="*50 + "\n")

print("Pregunta C: Pokémon más rápido por cada Tipo")
print(con.execute(query_c).fetchdf())
print("\n" + "="*50 + "\n")

print("Pregunta D: +40 movimientos y Total Stats > 400")
print(con.execute(query_d).fetchdf())
print("\n" + "="*50 + "\n")
