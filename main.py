import discord
from discord import Message
from discord.ext import commands
from config import TOKEN, DB_FILENAME
from db.database_manager import DBManager


class MyBot(commands.Bot):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.initial_extensions = ["cogs.weather", "cogs.moderator", "cogs.mikio"]
        self.db = DBManager(DB_FILENAME)

    async def setup_hook(self):
        for ext in self.initial_extensions:
            await self.load_extension(ext)

    async def on_ready(self):
        await self.tree.sync(guild=None)
        print("ready")

    async def on_message_delete(self, message):
        if message.author == self.user:
            return
        channel = self.get_channel(1368217587732840529)
        if channel:
            await channel.send(message.content)

bot = MyBot(command_prefix="!@#$%^&*(", intents=discord.Intents.all())

bot.run(TOKEN)