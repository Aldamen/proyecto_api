import json
import os
from fastapi import HTTPException
from models.schemas import EvaluacionResponse

def get_reglas_perfil(perfil_name: str) -> dict:
    """Simula la consulta a la base de datos de la Contract API leyendo el JSON local"""
    ruta_actual = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(ruta_actual, '..', 'data', 'perfiles.json')
    
    try:
        with open(json_path, 'r') as f:
            perfiles = json.load(f)
    except FileNotFoundError:
        raise HTTPException(status_code=500, detail="Base de datos de perfiles no encontrada.")
        
    perfil_lower = perfil_name.lower()
    
    if perfil_lower not in perfiles:
        raise HTTPException(status_code=404, detail=f"Perfil '{perfil_name}' no encontrado. Intenta con 'tanque' o 'atacante_rapido'.")
        
    return perfiles[perfil_lower]

def evaluar_pokemon(pokemon_name: str, perfil_name: str, pokemon_stats: dict, reglas: dict) -> EvaluacionResponse:
    """Compara las estadísticas del Pokémon contra las reglas del perfil"""
    es_apto = True
    mensaje = "El Pokémon cumple con todas las reglas del perfil."
    
    if pokemon_stats.get("hp", 0) < reglas.get("min_hp", 0):
        es_apto = False
    if pokemon_stats.get("defense", 0) < reglas.get("min_defense", 0):
        es_apto = False
    if pokemon_stats.get("attack", 0) < reglas.get("min_attack", 0):
        es_apto = False
    if pokemon_stats.get("speed", 0) < reglas.get("min_speed", 0):
        es_apto = False
        
    if not es_apto:
        mensaje = "El Pokémon NO cumple con las estadísticas mínimas requeridas para este perfil."
        
    return EvaluacionResponse(
        pokemon=pokemon_name,
        perfil_evaluado=perfil_name,
        es_apto=es_apto,
        stats_pokemon=pokemon_stats,
        reglas_aplicadas=reglas,
        mensaje=mensaje
    )