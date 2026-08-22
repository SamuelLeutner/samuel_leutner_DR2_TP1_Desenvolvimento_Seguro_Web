from fastapi import FastAPI
from routers import eventos, auth_router

app = FastAPI(title="Eventos API - Segura")

app.include_router(auth_router.router)
app.include_router(eventos.router)


@app.get("/")
def health_check():
    return {"status": "Serviço eventos-api online e funcionando."}
