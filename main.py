import discord
from discord import Message
from discord.ext import commands
from config import TOKEN


class MyBot(commands.Bot):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.initial_extensions = ["cogs.weather"]

    async def setup_hook(self):
        for ext in self.initial_extensions:
            await self.load_extension(ext)

    async def on_ready(self):
        await self.tree.sync(guild=None)
        print("ready")

    async def on_message(self, message):
        if message.author == self.user:
            return
        await message.channel.send(message.content)

bot = MyBot(command_prefix="!@#$%^&*(", intents=discord.Intents.all())

bot.run(TOKEN)