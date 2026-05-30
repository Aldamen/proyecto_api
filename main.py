from fastapi import FastAPI
from routers import contract, orchestrator

app = FastAPI(
    title="Pokémon Evaluator API",
    description="API compuesta por una Contract API y una Orchestrator API para evaluar perfiles de Pokémon.",
    version="1.0.0"
)

app.include_router(contract.router)
app.include_router(orchestrator.router)

@app.get("/", tags=["Health Check"])
def root():
    return {"mensaje": "La API está funcionando correctamente. Visita /docs para ver el Swagger."}