import sqlite3
import pandas as pd
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import os

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
DB_NAME = "data_tracker.db"

@app.get("/api/historico")
def get_historico():
    with sqlite3.connect(DB_NAME) as conn:
        # Aumentamos para 50 para o gráfico ter mais "corpo"
        df = pd.read_sql("SELECT * FROM monitoramento ORDER BY rowid DESC LIMIT 50", conn)
    
    return {
        "ticker": "BTC/USDT", 
        "dados": df.to_dict(orient="records")
    }

@app.get("/", response_class=HTMLResponse)
def read_root():
    # Caminho dinâmico para encontrar o HTML fora da pasta app/
    path = os.path.join("templates", "index.html")
    with open(path, "r", encoding="utf-8") as f:
        return f.read()