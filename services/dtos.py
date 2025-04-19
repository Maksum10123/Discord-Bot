from typing import NamedTuple

class WeatherDTO(NamedTuple):
    city: str
    weather: str
    temp: float
    like_temp: float
    humidity: int
    speed: float
    icon_url: str

