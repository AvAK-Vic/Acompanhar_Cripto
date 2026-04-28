import pandas as pd
import sqlite3
import requests
import time

DB_NAME = "data_tracker.db"
URL_API = "https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT"

def background_tracker():
    """Loop de coleta de dados"""
    while True:
        try:
            response = requests.get(URL_API)
            dados = response.json()
            
            df = pd.DataFrame([dados])
            df['timestamp'] = pd.Timestamp.now().strftime('%H:%M:%S')
            df['price'] = df['price'].astype(float)
            
            with sqlite3.connect(DB_NAME) as conn:
                df.to_sql('monitoramento', conn, if_exists='append', index=False)
            print(f"-> Dados persistidos no SQL: {df['timestamp'].iloc[0]}")
        except Exception as e:
            print(f"Erro na coleta: {e}")
        
        time.sleep(10) # 5 minutos