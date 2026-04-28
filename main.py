import uvicorn
import threading
import webbrowser
import time
from app.api import app
from app.tracker import background_tracker

def start_browser():
    time.sleep(2.5)
    webbrowser.open("http://127.0.0.1:8000")

if __name__ == "__main__":
    # 1. Inicia a coleta de dados (Thread 1)
    threading.Thread(target=background_tracker, daemon=True).start()
    
    # 2. Inicia o navegador (Thread 2)
    threading.Thread(target=start_browser, daemon=True).start()
    
    # 3. Inicia o servidor FastAPI (Processo Principal)
    print("Sistema Iniciado. Aguarde o navegador abrir...")
    uvicorn.run(app, host="127.0.0.1", port=8000)