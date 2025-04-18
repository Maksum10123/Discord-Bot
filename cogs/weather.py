import discord
from discord.ext import commands
from discord import app_commands, Interaction

class WeatherCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(description="Узнай погоду в своём городе!")
    async def get_weather(self, interaction: Interaction, city: str):
        embed = discord.Embed(title=city, description="Дождь",colour=discord.Colour.dark_blue())
        embed.add_field(name="Температура", value="18°C", inline=True)
        embed.add_field(name="Ощущается как", value="15°C", inline=True)
        embed.add_field(name="Влажность", value="100%", inline=True)
        embed.add_field(name="Скорость ветра", value="5 м/с", inline=True)
        embed.set_thumbnail(url="https://media.discordapp.net/attachments/1333424532681396294/1362902401862074449/photo_2025-04-05_23-50-49_2.jpg?ex=68041546&is=6802c3c6&hm=8bddf78c454d055ca147323ea8ca0cf94a99fafe4fc4e4410904b050cfb9b65c&=&format=webp&width=646&height=646")
        embed.set_footer(text="Ссылка на сайт где погода")

        await interaction.response.send_message(embed=embed)

async def setup(bot):
    await bot.add_cog(WeatherCog(bot))