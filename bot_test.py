import discord
import os
from dotenv import load_dotenv
from discord.ext import commands
load_dotenv()

print("Lancement du bot...")

bot = commands.Bot(command_prefix="!", intents=discord.Intents.all())

@bot.event
async def on_ready():
    print("Bot allumé !")
    # Synch des commande
    try:
        # Sync
        synced = await bot.tree.sync()
        print(f"Commandes slash synchronisées : {len(synced)}")

    except Exception as e:
        print(e)

@bot.event
async def on_message(message: discord.Message):
    # empecher le bot de s'auto appeler
    if message.author.bot:
        return
    
    if message.content.lower() == 'bonjour':
        channel = message.channel
        author = message.author
        await author.send("sallem")

    if message.content.lower() == 'salut':
        coucou_channel = bot.get_channel(1405164436683100200)
        await coucou_channel.send("Coucou")
        
@bot.tree.command(name="youtube", description="Envoie le lien de la chaîne YouTube du bot")
async def youtube(interaction: discord.Interaction):
    await interaction.response.send_message("Voici le lien de ma chaine : jte baise")

bot.run(os.getenv("DISCORD_TOKEN"))