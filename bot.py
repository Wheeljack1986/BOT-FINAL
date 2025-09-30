import discord
from discord.ext import commands
from deep_translator import GoogleTranslator
import requests
import pyttsx3
import random

def talk(text):
    engine = pyttsx3.init()  # object creation
    rate = engine.getProperty("rate")  # getting details of current speaking rate
    engine.setProperty("rate", 200)  # setting up new voice rat
    volume = engine.getProperty("volume")  # getting to know current volume level (min=0 and max=1)
    engine.setProperty("volume", 1.0)  # setting up volume level  between 0 and
    voices = engine.getProperty("voices")  # getting details of current voice
    engine.setProperty("voice", voices[0].id)  # changing index, changes voices. 1 for female
    pitch = engine.getProperty("pitch")  # Get current pitch value
    engine.setProperty("pitch", 75)  # Set the pitch (default 50) to 75 out of 100
    engine.say(text)
    engine.runAndWait()

#Permisos


intents = discord.Intents.default()
intents.message_content = True
#crear el bot
bot = commands.Bot(command_prefix="$", intents=intents)


#crear un comando


@bot.command()
async def hello(ctx):
    await ctx.send("¡Hola! Soy tu asistente ambiental virtual. Estoy aquí para enseñarte sobre el cuidado del planeta.")
    talk("¡Hola! Soy tu asistente ambiental virtual. Estoy aquí para enseñarte sobre el cuidado del planeta.")

@bot.command()
async def consejo(ctx):
    consejos = [
        "Apaga las luces cuando no las necesites para ahorrar energía.",
        "Reduce el uso de plásticos de un solo uso, usa botellas y bolsas reutilizables.",
        "Planta un árbol: ayudan a limpiar el aire y dar sombra.",
        "Evita dejar cargadores enchufados si no los usas.",
        "Separa tu basura en orgánica, reciclable y no reciclable.",
        "Camina, usa bicicleta o transporte público para reducir emisiones.",
        "Ahorra agua cerrando el grifo mientras te cepillas los dientes."
    ]
    consejo = random.choice(consejos)
    await ctx.send(f"Consejo ecológico: {consejo}")
    talk(f"Consejo ecológico: {consejo}")

bot.run("")
