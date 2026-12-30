import requests

def get_weather(city):
    if not city:
        return "Please tell me a city name, like 'weather in Mumbai'."

    # Step 1: convert city name to coordinates (geocoding)
    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
    geo_res = requests.get(geo_url).json()

    if "results" not in geo_res:
        return f"Couldn't find a place called '{city}'."

    location = geo_res["results"][0]
    lat, lon = location["latitude"], location["longitude"]
    place_name = location["name"]

    # Step 2: get current weather for those coordinates
    weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    weather_res = requests.get(weather_url).json()
    current = weather_res["current_weather"]

    temp = current["temperature"]
    windspeed = current["windspeed"]

    return f"It's currently {temp}°C in {place_name}, with wind speed {windspeed} km/h."