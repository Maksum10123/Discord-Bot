import discord
from discord.ext import commands
from discord import app_commands, Interaction
import random, time


class MikioCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(description="профиль")
    async def profile(self, interaction: Interaction):
        user_name = interaction.user.display_name
        id = interaction.user.id
        money = self.bot.db.get_money(user_id=id)
        level = self.bot.db.get_level(user_id=id)

        if level is None:
            self.bot.db.set_level(user_id=id, level=1)
        else:
            pass

        embed = discord.Embed(title=f"Профиль игрока — {user_name}",description="Стата в игре Микио!:",colour=discord.Colour.green())
        embed.add_field(name="Уровень", value=level, inline=True)
        embed.add_field(name="Баланс", value=money, inline=True)

        await interaction.response.send_message(embed=embed)

    @app_commands.command(description="ARBEITEN")
    async def mining(self, interaction: Interaction):
        id = interaction.user.id

        money = self.bot.db.get_money(user_id=id)
        level = self.bot.db.get_level(user_id=id)

        earned = random.randint(10, 100)
        money += earned
        self.bot.db.set_money(user_id=id, amount=money)

        n_level = random.randint(1,3)
        print(n_level)
        if n_level == 2:
            level += 1
            self.bot.db.set_level(user_id=id, level=level)

        embed = discord.Embed(title="Ты поработал",description="Вот твои результаты:",colour=discord.Colour.dark_gold())
        embed.add_field(name="Заработано", value=earned, inline=True)
        embed.add_field(name="Баланс", value=money, inline=True)
        embed.add_field(name="Уровень", value=level, inline=True)

        await interaction.response.send_message(embed=embed)

async def setup(bot):
    await bot.add_cog(MikioCog(bot))