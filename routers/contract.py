from fastapi import APIRouter
from services.evaluator import get_reglas_perfil

router = APIRouter(prefix="/contract", tags=["Contract API"])

@router.get("/reglas/{perfil_name}", summary="Obtener reglas de un perfil")
def obtener_reglas(perfil_name: str):
    """
    Retorna los requisitos mínimos de estadísticas para un perfil específico.
    Ejemplos de perfiles disponibles: 'tanque', 'atacante_rapido'
    """
    return get_reglas_perfil(perfil_name)