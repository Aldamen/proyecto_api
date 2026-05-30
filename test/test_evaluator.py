import pytest
from services.evaluator import evaluar_pokemon

def test_evaluar_pokemon_apto():
    #Mocks
    pokemon_name = "snorlax"
    perfil_name = "tanque"
    stats_falsas = {"hp": 160, "attack": 110, "defense": 105, "speed": 30}
    reglas_tanque = {"min_hp": 100, "min_defense": 100}
    
    resultado = evaluar_pokemon(pokemon_name, perfil_name, stats_falsas, reglas_tanque)
    
    assert resultado.es_apto is True
    assert resultado.pokemon == "snorlax"
    assert resultado.perfil_evaluado == "tanque"
    assert "cumple con todas las reglas" in resultado.mensaje

def test_evaluar_pokemon_no_apto():
    pokemon_name = "pikachu"
    perfil_name = "tanque"
    stats_falsas = {"hp": 35, "attack": 55, "defense": 40, "speed": 90} 
    reglas_tanque = {"min_hp": 100, "min_defense": 100}
    
    resultado = evaluar_pokemon(pokemon_name, perfil_name, stats_falsas, reglas_tanque)
    
    assert resultado.es_apto is False
    assert "NO cumple" in resultado.mensaje