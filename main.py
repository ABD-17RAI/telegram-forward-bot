import os
from telethon import TelegramClient, events
from telethon.sessions import StringSession

print("Starting bot...")

api_id = int(os.getenv("39337106"))
api_hash = os.getenv("ec2245f2a8d73fefa01567381b5219a5")
session_string = os.getenv("SESSION")

source_channel = "AnuragxCricket"
target_channel = "anuragdwivdi1"

client = TelegramClient(StringSession(session_string), api_id, api_hash)

@client.on(events.NewMessage(chats=source_channel))
async def handler(event):
    await client.forward_messages(target_channel, event.message)

client.start()
print("Bot running...")
client.run_until_disconnected()
