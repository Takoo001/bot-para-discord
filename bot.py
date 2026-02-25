import discord
import asyncio
import os

TOKEN = os.getenv("TOKEN")
CHANNEL_ID = 1066840557407711346

intents = discord.Intents.default()
client = discord.Client(intents=intents)

voice_client = None


@client.event
async def on_ready():
    global voice_client
    print(f"Conectado como {client.user}")

    await asyncio.sleep(2)

    channel = client.get_channel(CHANNEL_ID)
    if channel:
        voice_client = await channel.connect()


@client.event
async def on_voice_state_update(member, before, after):
    global voice_client

    if member.id == client.user.id and after.channel is None:
        await asyncio.sleep(5)
        channel = client.get_channel(CHANNEL_ID)
        if channel:
            voice_client = await channel.connect()


client.run(TOKEN)