import os
import asyncio
import discord
from discord.ext import commands

TOKEN = os.getenv("DISCORD_TOKEN")
AUDIO_FILE = os.getenv("AUDIO_FILE", "audio/sample.wav")

intents = discord.Intents.default()
intents.guilds = True
intents.voice_states = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"Zalogowano jako {bot.user} (ID: {bot.user.id})")
    print("Bot jest gotowy.")


@bot.event
async def on_voice_state_update(member, before, after):
    # Ignoruj boty
    if member.bot:
        return

    # Interesuje nas tylko sytuacja, gdy użytkownik DOŁĄCZA do kanału głosowego
    if before.channel is None and after.channel is not None:
        channel = after.channel
        guild = member.guild

        # Jeśli bot już jest na jakimś kanale w tej gildii
        voice_client = guild.voice_client

        try:
            if voice_client is None:
                voice_client = await channel.connect()
            else:
                if voice_client.channel != channel:
                    await voice_client.move_to(channel)

            if not os.path.isfile(AUDIO_FILE):
                print(f"[BŁĄD] Nie znaleziono pliku audio: {AUDIO_FILE}")
                return

            # Przygotowanie źródła audio
            source = discord.PCMVolumeTransformer(
                discord.FFmpegPCMAudio(AUDIO_FILE)
            )
            source.volume = 0.5

            # Funkcja wywoływana po zakończeniu odtwarzania
            def after_playing(error):
                if error:
                    print(f"[BŁĄD ODTWARZANIA] {error}")
                if voice_client and voice_client.is_connected():
                    coro = voice_client.disconnect()
                    future = asyncio.run_coroutine_threadsafe(coro, bot.loop)
                    try:
                        future.result()
                    except Exception as e:
                        print(f"[BŁĄD ROZŁĄCZANIA] {e}")

            # Jeśli nic teraz nie gra – odtwarzamy dźwięk
            if not voice_client.is_playing():
                voice_client.play(source, after=after_playing)
        except Exception as e:
            print(f"[WYJĄTEK] {e}")


if __name__ == "__main__":
    if not TOKEN:
        raise RuntimeError(
            "Brak zmiennej środowiskowej DISCORD_TOKEN. "
            "Ustaw DISCORD_TOKEN w konfiguracji Railway / lokalnie."
        )
    bot.run(TOKEN)
