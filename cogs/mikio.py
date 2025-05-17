import discord
from discord.ext import commands
from discord import app_commands, Interaction

class MikioCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(description="профиль")
    async def profile(self, interaction: Interaction):
        user_name = interaction.user.display_name

        embed = discord.Embed(title=f"Профиль игрока — {user_name}",description="Стата в игре Микио!:",colour=discord.Colour.green())
        embed.add_field(name="Уровень", value="52", inline=True)
        embed.add_field(name="Баланс", value="1568465415", inline=True)

        await interaction.response.send_message(embed=embed)

    @app_commands.command(description="ARBEITEN")
    async def mining(self, interaction: Interaction):
        embed = discord.Embed(title="Ты поработал",description="Вот твои результаты:",colour=discord.Colour.dark_gold())
        embed.add_field(name="Заработано", value="52", inline=True)
        embed.add_field(name="Баланс", value="552", inline=True)
        embed.add_field(name="Уровень", value="777", inline=True)

        await interaction.response.send_message(embed=embed)

async def setup(bot):
    await bot.add_cog(MikioCog(bot))