import discord
from discord.ext import commands
from discord import app_commands, Interaction
import random, datetime


class MikioCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(description="профиль")
    async def profile(self, interaction: Interaction):
        user_name = interaction.user.display_name
        id = interaction.user.id
        money = self.bot.db.get_money(user_id=id)
        level = self.bot.db.get_level(user_id=id)
        view = discord.ui.View()
        button = discord.ui.Button(style=discord.ButtonStyle.success, label="работа", custom_id="Test")
        async def response(interaction: Interaction):
            await self.mining.callback(self,interaction)
        button.callback = response
        view.add_item(button)

        if level is None:
            self.bot.db.set_level(user_id=id, level=1)
            level = 1
        else:
            pass

        embed = discord.Embed(title=f"Профиль игрока — {user_name}",description="Стата в игре Микио!:",colour=discord.Colour.green())
        embed.add_field(name="Уровень", value=level, inline=True)
        embed.add_field(name="Баланс", value=money, inline=True)
        embed.set_thumbnail(url=interaction.user.avatar.url)

        await interaction.response.send_message(embed=embed,view=view)

    @app_commands.command(description="ARBEITEN")
    async def mining(self, interaction: Interaction):
        id = interaction.user.id
        created_at = datetime.datetime.now()
        cooldown = self.bot.db.get_cooldown(user_id=id)
        cooldown = datetime.datetime.fromisoformat(cooldown)
        if created_at-datetime.timedelta(seconds=10) < cooldown:
            return await interaction.response.send_message("Харам", ephemeral=True)
        self.bot.db.set_cooldown(user_id=id, time=created_at.isoformat())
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

    @app_commands.command(description="Угадай число")
    async def guess(self, interaction: Interaction):
        id = interaction.user.id
        view = discord.ui.View()
        correct = random.randint(1,4)
        money = self.bot.db.get_money(user_id=id)
        earned = random.randint(10, 100)
        money += earned
        button1 = discord.ui.Button(style=discord.ButtonStyle.success, label="1", custom_id="1")
        button2 = discord.ui.Button(style=discord.ButtonStyle.success, label="2", custom_id="2")
        button3 = discord.ui.Button(style=discord.ButtonStyle.success, label="3", custom_id="3")
        button4 = discord.ui.Button(style=discord.ButtonStyle.success, label="4", custom_id="4")

        def random_button(number):
            async def callback(interaction: Interaction):
                if correct == number:
                    await interaction.response.send_message(f"Правильно. Ты заработал {earned} ДЭНЕГ")
                    self.bot.db.set_money(user_id=id, amount=money)
                else:
                    await interaction.response.send_message(f"Неправильно. Правильное число {correct}")
                await interaction.message.edit(view=None)
            return callback


        button1.callback = random_button(1)
        button2.callback = random_button(2)
        button3.callback = random_button(3)
        button4.callback = random_button(4)

        view.add_item(button1)
        view.add_item(button2)
        view.add_item(button3)
        view.add_item(button4)

        embed = discord.Embed(title="Угадай число", description="Я Загадал число от 1 до 4", colour=discord.Colour.dark_orange())
        embed.set_footer(text="Если угадаешь получишь ДЭНЬГИ")

        await interaction.response.send_message(embed=embed, view=view)


async def setup(bot):
    await bot.add_cog(MikioCog(bot))