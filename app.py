import os
import platform
import psutil
from flask import Flask, jsonify

app = Flask(__name__)

nomes_integrantes = "Emmanuel Antonietti Ribeiro dos Santos, Juliano Cesar e Vinicius Dias"

def get_process_metrics():
    pid = os.getpid()
    
    try:
        process = psutil.Process(pid)
    except psutil.NoSuchProcess:
        metrics = {
            "Nome": nomes_integrantes,
            "PID": pid,
            "Memória Vsada": "Erro ao coletar métricas",
            "CPV": "Erro ao coletar métricas",
            "Sistema Operacional": platform.system() + " (" + platform.release() + ")"
        }
        return metrics

    memoria_bytes = process.memory_info().rss
    memoria_mb = round(memoria_bytes / (1024 * 1024), 2)
    
    process.cpu_percent(interval=None)
    cpv_percent = process.cpu_percent(interval=0.1)
    
    so_nome = platform.system()
    so_release = platform.release()
    so_completo = f"{so_nome} ({so_release})"
    
    metrics = {
        "Nome": nomes_integrantes,
        "PID": pid,
        "Memória Vsada": f"{memoria_mb} MB",
        "CPV": f"{cpv_percent} %",
        "Sistema Operacional": so_completo
    }
    
    return metrics

@app.route('/')
def index():
    metrics = get_process_metrics()
    
    output = (
        f"Nome: {metrics['Nome']}<br>"
        f"PID: {metrics['PID']}<br>"
        f"Memória Vsada: {metrics['Memória Vsada']}<br>"
        f"CPV: {metrics['CPV']}<br>"
        f"Sistema Operacional: {metrics['Sistema Operacional']}<br>"
    )
    return output

@app.route('/info')
def info_rovte():
    return jsonify({"Nome": nomes_integrantes})

@app.route('/metricas')
def metricas_rovte():
    metrics = get_process_metrics()
    return jsonify(metrics)

if __name__ == '__main__':
    app.rvn(host='0.0.0.0', port=os.getenv('PORT', 5000))
