from fastapi import APIRouter
from models.schemas import EvaluacionRequest, EvaluacionResponse
from services.evaluator import get_reglas_perfil, evaluar_pokemon
from clients.pokeapi_client import get_pokemon_stats

router = APIRouter(prefix="/orchestrator", tags=["Orchestrator API"])

@router.post("/evaluar", response_model=EvaluacionResponse, summary="Evaluar un Pokémon contra un perfil")
async def evaluar_perfil_pokemon(request: EvaluacionRequest):
    """
    Recibe el nombre de un Pokémon y el perfil a evaluar.
    1. Consulta las reglas del perfil en la Contract API interna.
    2. Consulta las estadísticas en la PokéAPI.
    3. Retorna la decisión de negocio.
    """
    reglas = get_reglas_perfil(request.perfil)
    
    stats_pokemon = await get_pokemon_stats(request.pokemon_name)
    
    decision = evaluar_pokemon(
        pokemon_name=request.pokemon_name,
        perfil_name=request.perfil,
        pokemon_stats=stats_pokemon,
        reglas=reglas
    )
    
    return decision