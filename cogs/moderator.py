import discord
from discord.ext import commands
from discord import app_commands, Interaction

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
        self.bot.db.set_warns(user_id=id, warns=warns)
        await interaction.response.send_message(f"Варн выдан {id}", ephemeral=True)
        await member.send("Короче тебе выдали варн.")


async def setup(bot):
    await bot.add_cog(ModeratorCog(bot))