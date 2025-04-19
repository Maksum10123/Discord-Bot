import requests

from config import APIKEY
from services.dtos import WeatherDTO


class WeatherService:
    _weather_url = "https://api.openweathermap.org/data/2.5/weather"

    @classmethod
    def get_weather(cls, city: str, units: str = "metric", lang: str = "en"):
        response = requests.get(cls._weather_url, params={
            "q": city,
            "appid": APIKEY,
            "units": units,
            "lang": lang
        })

        if response.status_code == 200:
            return cls._parse_data_to_dto(response.json())

    @classmethod
    def _parse_data_to_dto(cls, data: dict) -> WeatherDTO:
        temp = data["main"]["temp"]
        like_temp = data["main"]["feels_like"]
        city = data["name"]
        weather = data["weather"][0]["description"]
        humidity = data["main"]["humidity"]
        speed = data["wind"]["speed"]
        icon_url = f"https://openweathermap.org/img/wn/{data['weather'][0]['icon']}@2x.png"
        return WeatherDTO(
            temp=temp,
            like_temp=like_temp,
            city=city,
            weather=weather,
            humidity=humidity,
            speed=speed,
            icon_url=icon_url
        )

if __name__ == "__main__":
    weather = WeatherService.get_weather("Дортмунд", lang="ru")
    print(weather)
    print(weather.temp)