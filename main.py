from pyrogram import Client, filters, idle
from dotenv import load_dotenv
import os

load_dotenv()

API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
BOT_TOKEN = os.getenv("BOT_TOKEN")
BOT_CHAT_ID = int(os.getenv("BOT_CHAT_ID"))

# Клиент твоего аккаунта (только слушает входящие)
app = Client("my_account", api_id=API_ID, api_hash=API_HASH)

# Клиент бота (отправляет сообщения)
bot = Client("bot_session", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

@app.on_message(filters.incoming)
async def forward_to_bot(client, message):
    try:
        if message.text:
            await bot.send_message(chat_id=BOT_CHAT_ID, text=f"{message.from_user.first_name}: {message.text}")
        else:
            await bot.forward_messages(chat_id=BOT_CHAT_ID, from_chat_id=message.chat.id, message_ids=message.id)
    except Exception as e:
        print(f"Ошибка пересылки: {e}")

print("Скрипт запущен...")

async def main():
    async with app, bot:
        await idle()

app.run(main())