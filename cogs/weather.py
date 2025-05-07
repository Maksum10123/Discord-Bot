import discord
from discord.ext import commands
from discord import app_commands, Interaction
from services.weather_service import WeatherService

class WeatherCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(description="Узнай погоду в своём городе!")
    @app_commands.describe(city="Город")
    async def get_weather(self, interaction: Interaction, city: str):
        weather = WeatherService.get_weather(city, lang="ru")

        embed = discord.Embed(title=weather.city, description=weather.weather,colour=discord.Colour.dark_blue())
        embed.add_field(name="Температура", value=f"{weather.temp} °C", inline=True)
        embed.add_field(name="Ощущается как", value=f"{weather.like_temp} °C", inline=True)
        embed.add_field(name="Влажность", value=f"{weather.humidity} %", inline=True)
        embed.add_field(name="Скорость ветра", value=f"{weather.speed} м/с", inline=True)
        embed.set_thumbnail(url=weather.icon_url)
        embed.set_footer(text="Данные: OpenWeather — https://openweathermap.org/")

        await interaction.response.send_message(embed=embed)

async def setup(bot):
    await bot.add_cog(WeatherCog(bot))