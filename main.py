from fastapi import FastAPI
from чернетка import calculate

app = FastAPI()

@app.get("/calculate")
def run(km: float, liters: float):
    result = calculate(km, liters)
    return {"consumption": round(result, 2)}