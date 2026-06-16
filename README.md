# Sistema Automatizado de Monitoreo de Seguridad e Inteligencia de Amenazas (SecOps)

## 📝 Descripción del Proyecto

Este proyecto implementa una solución automatizada de respuesta ante incidentes de seguridad (_SecOps_). Simula la detección de accesos no autorizados en la infraestructura corporativa, analiza la reputación de la IP atacante en tiempo real utilizando APIs de Inteligencia de Amenazas y orquesta alertas críticas inmediatas hacia canales de comunicación operativa.

El objetivo principal es reducir el tiempo de respuesta ante incidentes (MTTR) mediante la automatización, filtrando falsos positivos y aislando amenazas confirmadas sin intervención humana inicial.

## 🏗️ Arquitectura del Sistema

El flujo de datos del ecosistema sigue la siguiente lógica:

1. **Simulador de Amenazas (Python):** Valida y transmite un payload estructurado en JSON simulando un ataque de fuerza bruta.
2. **Orquestador Central (n8n):** Recibe el evento mediante un Webhook y extrae los indicadores de compromiso (IoC).
3. **Enriquecimiento de Amenazas (AbuseIPDB API):** Consulta en tiempo real el nivel de confianza de abuso de la IP origen.
4. **Lógica de Negocio y Mitigación (If/Switch):** Evalúa la criticidad. Si la IP es una amenaza confirmada (Score > 50%), dispara la ruta de alerta.
5. **Notificación de Incidentes (Telegram Bot):** Envía una alerta de seguridad formateada en Markdown al equipo de guardia.

## 🛠️ Tecnologías y Herramientas

- **Python 3.x:** Lógica del simulador emisor.
- **Pydantic (v2):** Validación estricta de esquemas de datos y payloads JSON.
- **n8n:** Motor de orquestación y automatización del flujo de trabajo (_Workflow Automation_).
- **AbuseIPDB API:** Plataforma de Inteligencia de Amenazas (_Threat Intelligence_).
- **Telegram Bot API:** Canal de mensajería instantánea para operaciones DevOps/SecOps.

## 📂 Estructura del Repositorio

```text
secops-threat-intelligence/
├── config/
│   └── .env.example        # Plantilla de variables de entorno locales
├── n8n/
│   └── workflow.json       # Flujo de n8n sanitizado para importación
├── src/
│   └── simulator.py        # Script emisor de eventos con validación Pydantic
├── .gitignore              # Exclusión de archivos sensibles (.env, venv)
├── README.md               # Documentación del proyecto
└── requirements.txt        # Dependencias del proyecto Python
```

## 🚀 Instrucciones de Configuración y Despliegue

Requisitos Previos
Instancia de n8n activa (local o nube).

Cuenta gratuita en AbuseIPDB para obtener una API Key.

Un bot de Telegram creado mediante @BotFather.

Configuración del Simulador (Python)
Clona este repositorio, crea tu entorno virtual e instala las dependencias:

Bash
git clone [https://github.com/Leonardop448/Sistema-Automatizado-de-Monitoreo-de-Seguridad-e-Inteligencia-de-Amenazas--SecOps-.git](https://github.com/Leonardop448/Sistema-Automatizado-de-Monitoreo-de-Seguridad-e-Inteligencia-de-Amenazas--SecOps-.git)
cd Sistema-Automatizado-de-Monitoreo-de-Seguridad-e-Inteligencia-de-Amenazas--SecOps-
python -m venv venv
source venv/bin/activate # En Windows usa: venv\Scripts\activate
pip install -r requirements.txt
Crea un archivo .env dentro de la carpeta raíz basándote en config/.env.example y añade la URL del Webhook Test de tu n8n:

N8N_WEBHOOK_URL=https://tu-instancia-n8n/webhook-test/secops-alert

## Configuración de n8n

Crea un nuevo flujo de trabajo en tu panel de n8n.

Ve al menú superior derecho, selecciona Import from File y carga el archivo n8n/workflow.json provisto en este repositorio.

Configura tus credenciales en el nodo de Telegram y tu API Key en el nodo HTTP Request de AbuseIPDB.

Recuerda reemplazar los marcadores de posición (YOUR_TELEGRAM_CHAT_ID) por tus datos correspondientes.

Haz clic en Listen for test event.

Ejecución de la Prueba

Ejecuta el simulador para enviar una alerta de prueba:

Bash
python src/simulator.py

Verifica que el flujo se ejecute correctamente en n8n y que recibas la notificación estructurada en tu canal de Telegram.

## 🛡️ Prácticas de Seguridad Aplicadas

Variables de Entorno: Uso estricto de .env para asegurar que ningún endpoint, token o credencial real sea expuesto en el código público.

Validación de Datos: Uso de tipos estricto con Pydantic para evitar la inyección de payloads malformados al orquestador.

Sanitización de Flujos: El archivo JSON de n8n fue limpiado de identificadores personales antes de su publicación.
