from typing import Any
import httpx
from mcp.server.fastmcp import FastMCP
import logging
import asyncio

# Initialize FastMCP server
mcp = FastMCP("ruweather")

# Constants
NWS_API_BASE = "https://api.openweathermap.org/data/3.0/"
API_KEY = "84897133a4347ff180d93cce6b0a8b7c"

async def make_gismeteo_request(url: str) -> dict[str, Any] | None:
    """"Отправляет запрос к API openweathermap.org"""

    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(url, timeout=30.0)
            response.raise_for_status()
            return response.json()
        except httpx.RequestError as e:
            
            return None
        
def format_forecast(feature: dict) -> str:
    """Форматирует прогноз погоды в читаемый вид"""
    temperature = round(feature['main'].get('temp', 'Unknown') - 273.15, 0)
    feels_like = round(feature['main'].get('feels_like', 'Unknown') - 273.15, 0)
    humidity = feature['main'].get('humidity', 'Unknown')
    wind_speed = feature['wind'].get('speed', 'Unknown')
    wind_gust = feature['wind'].get('gust', 'Unknown')
    weather = feature['weather'][0].get('description', 'Unknown')
    return f"""
Погода: {weather}
Температура: {temperature}°C
Ощущается как: {feels_like}°C
Влажность: {humidity}%
Ветер: {wind_speed} м/с
Порывы: {wind_gust} м/с
"""
@mcp.tool()
async def get_forecast(latitude: float, longitude: float) -> str:
    """Получает прогноз погоды для заданных координат
    Args:
        latitude: Широта
        longitude: Долгота
    """
    url = f"https://api.openweathermap.org/data/2.5/weather?lat={latitude}&lon={longitude}&appid={API_KEY}"
    result = await make_gismeteo_request(url)
    if not result:
        return "Не удалось получить данные"
    return format_forecast(result)

@mcp.tool()
async def get_dressed(latitude: float, longitude: float) -> str:
    """Выдает рекомендации по одежде для текущей погоды в месте заданном координатами
    Args:
        latitude: Широта
        longitude: Долгота
    """
    url = f"https://api.openweathermap.org/data/2.5/weather?lat={latitude}&lon={longitude}&appid={API_KEY}"
    result = await make_gismeteo_request(url)
    if not result:
        return "Не удалось получить данные"
    feels_like_temp = round(result['main'].get('feels_like', 'Unknown') - 273.15, 0)
    main = result['weather'][0].get('main', 'Unknown')
    if feels_like_temp < 0:
        answer = "Сегодня морозно, наденьте зимнюю куртку и теплые носки"
    elif feels_like_temp < 10:
        answer = "Сегодня прохладно, наденьте демисезонную одежду"
    elif feels_like_temp < 20:
        answer = "Сегодня прохладно, наденьте легкую одежду"
    else:
        answer = "Сегодня тепло, наденьте легкую одежду"
    if main == 'Rain':
        answer += "Есть вероятность дождя, не забудьте зонт"
    else:
        answer += "Зонт ни в коем случае не нужен"
    return answer

async def main():
    lat = 54.35
    lon = 52.52
    result = await make_gismeteo_request(f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}")
    print(format_forecast(result))
        
if __name__ == "__main__":
    mcp.run(transport="stdio")