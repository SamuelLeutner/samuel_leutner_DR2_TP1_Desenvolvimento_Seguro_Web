from fastapi import FastAPI
from routers import eventos

app = FastAPI()

app.include_router(eventos.router)


@app.get("/")
def health_check():
    return {"status": "Serviço eventos-api online e funcionando."}
