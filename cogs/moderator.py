import discord
from discord.ext import commands
from discord import app_commands, Interaction
import datetime

class ModeratorCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(description="Пред")
    async def warn(self, interaction: Interaction, member: discord.Member):
        id = member.id
        print(id)
        warns = self.bot.db.get_warns(user_id=id)
        if warns is None:
            warns = 1
        else:
            warns += 1
        if warns == 4:
            warns = 0
            await member.timeout(datetime.timedelta(seconds=30),reason="Нарушил Правила 4 РАЗА!!")

        self.bot.db.set_warns(user_id=id, warns=warns)
        await interaction.response.send_message(f"Варн выдан {id}", ephemeral=True)
        await member.send("Короче тебе выдали варн.")

    @app_commands.command(description="Канал")
    async def set_channel(self, interaction: Interaction, channel: discord.TextChannel):
        self.bot.db.set_channel(guild_id=interaction.guild_id, channel_id=channel.id)
        await interaction.response.send_message("Всё", ephemeral=True)


async def setup(bot):
    await bot.add_cog(ModeratorCog(bot))