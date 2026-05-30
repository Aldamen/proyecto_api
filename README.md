# Prueba Técnica: Analista de Información - Fundación delamujer

Este repositorio contiene la solución completa a la prueba técnica para el cargo de Analista de Información. El proyecto aborda la construcción de un Data Warehouse analítico (DWH) basado en la PokéAPI y el desarrollo de un ecosistema de APIs mediante una arquitectura por capas.

---

## Parte 1: Data Warehouse y Consultas Analíticas (OLAP)

### Sustentación Técnica del Modelo Dimensional
Para garantizar la eficiencia de las consultas (OLAP) y evitar la duplicación de métricas al realizar agregaciones matemáticas, el modelo se diseñó con el siguiente estándar:

**Grano de la Tabla de Hechos:** La tabla `fact_pokemon_stats` contiene **estrictamente un (1) registro por cada Pokémon**, almacenando únicamente las métricas base (HP, Attack, Defense, etc.) y su llave subrogada.

**Manejo de Relaciones M:N:** Dado que un Pokémon posee múltiples tipos, habilidades y movimientos, se implementó un esquema apoyado en **Tablas Puente (Bridge Tables)** (`bridge_pokemon_type`, `bridge_pokemon_ability`, `bridge_pokemon_move`). Estas aíslan la multiplicidad para que los JOINs analíticos no generen productos cartesianos sobre la tabla de hechos.

**Llaves y Tipado:** Se utilizaron Surrogate Keys (SK) de tipo numérico generadas durante la extracción, separando la arquitectura del DWH de las llaves naturales (IDs de la API).

### Estructura de Datos
El proceso ETL extrae los datos y genera 8 archivos `.parquet` (Tablas de Hechos y Dimensiones) ubicados en la carpeta `data_parquet/`, listos para análisis. Las consultas analíticas solicitadas (Preguntas A, B, C y D) se resolvieron bajo dialecto SQL estándar y se probaron en memoria utilizando DuckDB.

---

## Parte 2: Arquitectura de APIs (FastAPI)

Se desarrolló un sistema backend en Python bajo una **Arquitectura por Capas**, separando responsabilidades de enrutamiento, lógica de negocio y consumo de servicios externos.

**Contract API:** Actúa como el motor de reglas estáticas, exponiendo los requisitos mínimos de estadísticas para que un Pokémon sea apto en un perfil (ej. "Tanque", "Atacante Rápido"). Los datos persisten en un JSON local.

**Orchestrator API:** Recibe el requerimiento del usuario, consulta las reglas en la Contract API, realiza peticiones asíncronas (`httpx`) a la PokéAPI externa, mapea los resultados y ejecuta el servicio de evaluación para retornar una decisión de negocio estructurada.

---

## Instrucciones de Despliegue y Ejecución

El proyecto está diseñado para ser completamente replicable. Siga estos pasos:

### 1. Preparación del Entorno
Clonar el repositorio e instalar las dependencias:

```bash
git clone <URL_DEL_REPOSITORIO>
cd <NOMBRE_DEL_REPOSITORIO>
python -m venv venv

# Activar entorno (Windows)
venv\Scripts\activate

# Instalar requerimientos
pip install pandas requests pyarrow duckdb fastapi uvicorn httpx pytest

Desde la raíz del repositorio, ejecute el script ETL para extraer los datos de la PokéAPI y generar la carpeta con los archivos .parquet:

Bash
python etl_pokemon.py
Para validar las reglas de negocio en SQL y ver los resultados de las consultas solicitadas en la consola:

Bash
python test/test_sql.py
al ejecutar este test en la terminal se encuentra el resultado del Punto 1.

Ejecutar la Parte 2 (APIs y Pruebas Unitarias)

Asegúrese de estar en la raíz del proyecto para ejecutar las pruebas unitarias de la lógica principal de evaluación:

Bash
python -m pytest
Para levantar el servidor web de FastAPI:

Bash
python -m uvicorn main:app --reload
Una vez iniciado, acceda a la Documentación Interactiva (Swagger UI) en su navegador:
👉 http://127.0.0.1:8000/docs

Desde el Swagger, puede probar directamente el endpoint POST /orchestrator/evaluar enviando un payload como:

JSON
{
  "pokemon_name": "snorlax",
  "perfil": "tanque"
}