# Proyecto Agente IA – Telegram + Flask + Frontend

Este proyecto consiste en un **agente inteligente conectado a Telegram** que detecta enlaces compartidos en un grupo, extrae automáticamente la información (título, resumen, imagen, enlace, fecha) y la guarda en un **backend con Flask**.  
Posteriormente, las noticias se muestran en un **frontend web sencillo en HTML/CSS**.

---

## 🚀 Tecnologías utilizadas
- **Python** con Telethon (para conectarse a Telegram).  
- **Flask** como backend (API REST).  
- **Requests** para enviar los datos desde el agente al backend.  
- **Frontend** en HTML/CSS para visualizar las noticias.  
- **Entorno virtual** (`.venv`) para manejar dependencias.  

---

## ⚙️ Pasos de ejecución

### 1. Clonar el repositorio
git clone <URL-del-repo>
cd agent
2. Crear entorno virtual
python -m venv .venv
3. Activar entorno virtual

En Windows (PowerShell):

.venv\Scripts\activate

4. Instalar dependencias
pip install -r requirements.txt

5. Configurar variables de entorno

En el archivo .env:

TELEGRAM_API_ID=TU_API_ID
TELEGRAM_API_HASH=TU_API_HASH
TELEGRAM_SESSION=anon
TELEGRAM_CHAT_ID=-4945424696
BACKEND_URL=http://127.0.0.1:5000/api/posts

6. Ejecutar el backend
cd webapp\backend
python app.py

7. Ejecutar el agente

En otra terminal:

python agent.py


Cuando el bot detecta un enlace en el grupo de Telegram, pregunta si lo quieres Aceptar, Rechazar o Modificar.
Si se acepta, el post se guarda en el backend.

8. Ver el frontend

Abrir en navegador:

frontend/index.html

## 📸 Capturas de funcionamiento

### 1. Agente detectando URL en Telegram
![agent](captures/agent.png)

### 2. Backend guardando el post
![backend](captures/backend.png)

### 3. Frontend mostrando las noticias recopiladas
![frontend](captures/frontend.png)

### 4. Funcionalidad "Leer más"
![leer-mas](captures/leer-mas.png)


👤 Autor

Lucas Dos Reis Rocha – 2025