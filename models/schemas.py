from pydantic import BaseModel
from typing import Dict, Any

class ReglasPerfil(BaseModel):
    min_hp: int = 0
    min_defense: int = 0
    min_attack: int = 0
    min_speed: int = 0

class EvaluacionRequest(BaseModel):
    pokemon_name: str
    perfil: str

class EvaluacionResponse(BaseModel):
    pokemon: str
    perfil_evaluado: str
    es_apto: bool
    stats_pokemon: Dict[str, int]
    reglas_aplicadas: Dict[str, int]
    mensaje: str