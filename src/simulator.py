import os
import time
from datetime import datetime
from typing import Dict, Any, Optional
import requests
from pydantic import BaseModel, Field, IPvAnyAddress
from dotenv import load_dotenv

# Cargar variables de entorno (para proteger la URL del Webhook de n8n)
load_dotenv()

# ==========================================
# MODELOS DE DATOS (Esquemas Pydantic)
# ==========================================

class EventDetails(BaseModel):
    attempted_user: str = Field(..., description="Usuario que intentó el acceso")
    failure_count: int = Field(..., ge=1, description="Número de intentos fallidos")
    location_hint: Optional[str] = "Unknown"

class SecurityEvent(BaseModel):
    event_id: str = Field(..., description="ID único del evento de seguridad")
    timestamp: str = Field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    event_type: str = Field(..., description="Tipo de incidente (e.g., bruteforce, sql_injection)")
    severity: str = Field(..., description="Severidad inicial: low, medium, high")
    source_ip: str = Field(..., description="IP origen del atacante (validada implícitamente)")
    target_host: str = Field(..., description="Servidor o recurso afectado")
    user_agent: str = Field(..., description="User Agent del atacante o herramienta detectada")
    details: EventDetails


# ==========================================
# FUNCIÓN PRINCIPAL DE ENVÍO
# ==========================================

def send_security_alert(payload: SecurityEvent):
    """
    Envía el evento de seguridad validado hacia el Webhook de n8n.
    """
    # Obtenemos la URL de n8n desde las variables de entorno
    n8n_webhook_url = os.getenv("N8N_WEBHOOK_URL")
    
    if not n8n_webhook_url:
        print("[⚠️ ERROR]: La variable N8N_WEBHOOK_URL no está configurada en el entorno.")
        return

    print(f"[🔄 INFO]: Validando y serializando evento {payload.event_id}...")
    
    # Convertimos el modelo Pydantic a un diccionario/JSON nativo de Python
    json_data = payload.model_dump()

    try:
        print(f"[🚀 ENVIANDO]: Transmitiendo alerta a n8n para la IP {payload.source_ip}...")
        response = requests.post(n8n_webhook_url, json=json_data, timeout=10)
        
        # Lanza una excepción si el estado HTTP es un error (4xx o 5xx)
        response.raise_for_status() 
        
        print(f"[✅ ÉXITO]: Alerta recibida por n8n. Código de respuesta: {response.status_code}")
        
    except requests.exceptions.Timeout:
        print("[❌ ERROR]: La solicitud a n8n expiró (Timeout).")
    except requests.exceptions.HTTPError as http_err:
        print(f"[❌ ERROR HTTP]: Fallo en la comunicación con n8n: {http_err}")
    except requests.exceptions.RequestException as e:
        print(f"[❌ ERROR INESPERADO]: {e}")


# ==========================================
# EJECUCIÓN DEL SIMULADOR
# ==========================================

if __name__ == "__main__":
    print("--- INICIANDO SIMULADOR DE EVENTOS DE SECOPS ---")
    
    # 1. Simulación de un ataque real de fuerza bruta (IP de salida Tor maliciosa conocida)
    alert_payload = SecurityEvent(
        event_id=f"evt_{int(time.time())}",
        event_type="unauthorized_access_attempt",
        severity="medium",
        source_ip="185.220.101.5",  # IP real que usaremos para probar en la API de reputación
        target_host="production-db-01",
        user_agent="Mozilla/5.0 (Hydra Bruteforce Tool)",
        details=EventDetails(
            attempted_user="root",
            failure_count=18,
            location_hint="Exit Node Tor"
        )
    )
    
    # 2. Ejecutar la función de envío
    send_security_alert(alert_payload)