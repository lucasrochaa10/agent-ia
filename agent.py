import os
import requests
import datetime
from telethon import TelegramClient, events
from dotenv import load_dotenv
from bs4 import BeautifulSoup

# Cargar variables de entorno
load_dotenv()

api_id = int(os.getenv("TELEGRAM_API_ID"))
api_hash = os.getenv("TELEGRAM_API_HASH")
session_name = os.getenv("TELEGRAM_SESSION", "anon")
chat_id = os.getenv("TELEGRAM_CHAT_ID")

# URL de tu backend Flask
BACKEND_URL = "http://127.0.0.1:5000/api/posts"

client = TelegramClient(session_name, api_id, api_hash)


def extract_post_data(url):
    """Scrapea título, resumen e imagen de una URL"""
    try:
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, "html.parser")

        title = (
            soup.find("meta", property="og:title")
            or soup.find("title")
        )
        summary = soup.find("meta", property="og:description")
        image = soup.find("meta", property="og:image")

        return {
            "title": title["content"] if title and title.has_attr("content") else (title.get_text() if title else "Título automático"),
            "summary": summary["content"] if summary else "Resumen automático",
            "url": url,
            "image": image["content"] if image else "https://via.placeholder.com/400x200.png?text=Sin+Imagen",
            "date": datetime.date.today().strftime("%Y-%m-%d"),
        }

    except Exception as e:
        print(f"⚠️ Error al scrapear {url}: {e}")
        return {
            "title": "Título automático",
            "summary": "Resumen automático",
            "url": url,
            "image": "https://via.placeholder.com/400x200.png?text=Sin+Imagen",
            "date": datetime.date.today().strftime("%Y-%m-%d"),
        }


@client.on(events.NewMessage(chats=int(chat_id)))
async def handler(event):
    text = event.message.message
    urls = [word for word in text.split() if word.startswith("http")]

    for url in urls:
        print(f"\n🔗 URL detectada: {url}")

        # Extraer datos automáticamente
        post = extract_post_data(url)
        print("\n📄 Vista previa automática:")
        print(f"Título: {post['title']}")
        print(f"Resumen: {post['summary']}")
        print(f"Imagen: {post['image']}")

        # Preguntar al humano
        decision = input("\n¿Aceptar (A), Rechazar (R) o Modificar (M)? ").strip().upper()

        if decision == "R":
            print("❌ Noticia rechazada.")
            continue

        if decision == "M":
            print("✏️ Modificación manual:")
            nuevo_titulo = input("Nuevo título (Enter para dejar el actual): ").strip()
            nuevo_resumen = input("Nuevo resumen (Enter para dejar el actual): ").strip()
            nueva_imagen = input("URL de la imagen (Enter para dejar la actual): ").strip()

            if nuevo_titulo:
                post["title"] = nuevo_titulo
            if nuevo_resumen:
                post["summary"] = nuevo_resumen
            if nueva_imagen:
                post["image"] = nueva_imagen

        # Enviar al backend
        try:
            response = requests.post(BACKEND_URL, json=post)
            if response.status_code == 201:
                print(f"✅ Post guardado en backend: {post['title']}")
            else:
                print(f"⚠️ Error al guardar: {response.text}")
        except Exception as e:
            print(f"⚠️ Error de conexión al backend: {e}")


print("Conectando a Telegram...")
with client:
    client.run_until_disconnected()
