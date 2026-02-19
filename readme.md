# 🛡️ SentinelBot - Real-time Log Monitor & IDS

Un Sistema de Detección de Intrusos (IDS) ligero desarrollado en Python. Monitoriza los logs de un servidor web Apache en tiempo real y alerta al equipo de seguridad (Blue Team) vía Telegram ante posibles ataques.

## 🎯 Características (Features)
* **Monitorización en Tiempo Real:** Lectura continua del archivo `access.log` sin sobrecargar el sistema.
* **Detección por Firmas:** Identifica patrones de ataques comunes (Regex / String matching):
  * SQL Injection (`UNION SELECT`)
  * Local File Inclusion - LFI (`/etc/passwd`)
  * Escaneos automatizados (`Nmap`, `Masscan`)
* **Decodificación de URLs:** Evade técnicas simples de ofuscación traduciendo automáticamente caracteres como `%20`.
* **Alertas Instantáneas:** Integración con la API de Telegram para reducir el Tiempo Medio de Respuesta (MTTR).

## 🛠️ Tecnologías
* Python 3
* Librerías: `requests`, `urllib`, `time`
* Linux (Ubuntu Server) / Apache2

## ⚙️ Instalación y Uso

1. Clonar el repositorio:
   ```bash
   git clone [https://github.com/oscartpdev/SecurityBot.git](https://github.com/oscartpdev/SecurityBot.git)
   cd SentinelBot