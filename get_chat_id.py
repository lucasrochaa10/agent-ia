from telethon import TelegramClient

api_id = 23498198  # <-- tu API ID
api_hash = "814c1971434dd879c1678e52ceb60694"  # <-- tu API HASH
session = "anon"   # creará un archivo anon.session

async def main():
    async with TelegramClient(session, api_id, api_hash) as client:
        print("Conectado. Listando tus chats...")
        async for dialog in client.iter_dialogs():
            print(f"{dialog.name} -> {dialog.id}")

import asyncio
asyncio.run(main())
