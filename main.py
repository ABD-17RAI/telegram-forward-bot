from telethon import TelegramClient, events

api_id = 39337106
api_hash = "ec2245f2a8d73fefa01567381b5219a5"

source_channel = "tosssurya17"
target_channel = "anuragdwivdi1"

client = TelegramClient('session', api_id, api_hash)

@client.on(events.NewMessage(chats=source_channel))
async def handler(event):
    await client.forward_messages(target_channel, event.message)

client.start()
print("Bot running...")
client.run_until_disconnected()
