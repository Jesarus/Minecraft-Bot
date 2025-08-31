import discord
from discord import option
import os
from dotenv import load_dotenv
import requests

load_dotenv()

intents = discord.Intents.default()
bot = discord.Bot(intents=intents)

@bot.event
async def on_ready():
    print(f'Bot conectado como {bot.user}')

@bot.slash_command(
    name="open_server",
    description="Abre o servidor!",
    guild_ids=[928314868703051866]
)
async def open_server(ctx):
    # Envia uma requisição GET para o backend
    response = requests.get("http://192.168.0.6:5000/endpoint")
    if response.status_code == 200:
        await ctx.respond(f'Olá, {ctx.author.mention}! Abrindo o servidor.')
    else:
        await ctx.respond(f'Erro ao comunicar com o backend.')

@bot.slash_command(name="close_server", description="Fecha o servidor!")
async def close_server(ctx):
    await ctx.respond(f'Olá, {ctx.author.mention}! Fechando o servidor.')

TOKEN = os.getenv("DISCORD_TOKEN")

bot.run(TOKEN)