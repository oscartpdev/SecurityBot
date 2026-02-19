import time
import requests
import urllib.parse 

# CONFIGURACIÓN
LOG_FILE = "/var/log/apache2/access.log"
TOKEN = "Token del Bot de Telegram"  # Reemplaza con tu token real
CHAT_ID = "ID del Chat de Telegram"  # Reemplaza con tu chat ID real

def enviar_telegram(msg):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": "🚨 ALERTA SOC: " + msg
    }
    try:
        requests.post(url, data=payload)
        print(f" -> Alerta enviada a Telegram!")
    except Exception as e:
        print(f"Error enviando a Telegram: {e}")

def vigilar():
    print(f"[*] Monitorizando: {LOG_FILE}")
    f = open(LOG_FILE, "r")                                    
    f.seek(0, 2)

    while True:
        linea = f.readline()
        if not linea:
            time.sleep(0.5)
            continue

        linea_decodificada = urllib.parse.unquote(linea).lower()

        if "union select" in linea_decodificada:
            print(" -> ¡ATAQUE DETECTADO! Enviando alerta...") 
            enviar_telegram(f"SQL Injection Detectado: {linea}")

        elif "nmap" in linea_decodificada or "masscan" in linea_decodificada:
            enviar_telegram(f"Escaneo de Puertos Detectado: {linea}")

        elif "etc/passwd" in linea_decodificada:
            enviar_telegram(f"Intento de LFI detectado: {linea}")

if __name__ == "__main__":
    print("--- INICIANDO SENTINEL IDS (V2) ---")
    vigilar()