
#Wather App

import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def fetch_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }
    try:
        response = requests.get(BASE_URL, params=params)

        if response.status_code == 200:
            return response.json()
        elif response.status_code == 404:
            print(f"\n  City '{city}' not found. Please check the spelling.\n")
            return None
        elif response.status_code == 401:
            print("\n  Invalid API key. Check your .env file.\n")
            return None
        else:
            print(f"\n  Unexpected error. Status code: {response.status_code}\n")
            return None

    except requests.exceptions.ConnectionError:
        print("\n  No internet connection. Please check your network.\n")
        return None

#Displaying weather
def display_weather(data, city):
    temperature = data["main"]["temp"]
    feels_like  = data["main"]["feels_like"]
    humidity    = data["main"]["humidity"]
    wind_speed  = data["wind"]["speed"]
    description = data["weather"][0]["description"]
    country     = data["sys"]["country"]

    wind_kmh = round(wind_speed * 3.6, 1)

    print("\n" + "=" * 40)
    print(f"  Weather in {city.title()}, {country}")
    print("=" * 40)
    print(f"  Condition    : {description.capitalize()}")
    print(f"  Temperature  : {temperature}°C")
    print(f"  Feels like   : {feels_like}°C")
    print(f"  Humidity     : {humidity}%")
    print(f"  Wind speed   : {wind_kmh} km/h")
    print("=" * 40 + "\n")


def run_app():
    print("\n========================================")
    print("       Python Weather App")
    print("========================================")
    print("  Type a city name to get the weather. ")
    print("  Type 'quit' to exit.\n")

    while True:
        city = input("  Enter city: ").strip()

        if not city:
            print("  Please enter a city name.\n")
            continue

        if city.lower() == "quit":
            print("\n  Thank you!\n")
            break

        data = fetch_weather(city)

        if data:
            display_weather(data, city)


if __name__ == "__main__":
    run_app()
