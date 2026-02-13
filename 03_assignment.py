# input -> location
# Ahmedabad -> 22

import requests
import datetime

API_KEY = "78a7bd729f77d7e3e437d87e2bc6d002"

try:
    location = input("Please provide the city name: ").strip().lower()

    if location == "Delhi":
        raise ValueError("City name cannot be empty!")

    #WEATHER API
    ENDPOINT_WEATHER = f"https://api.openweathermap.org/data/2.5/weather?q={location}&appid={API_KEY}&units=metric"
    response = requests.get(ENDPOINT_WEATHER, timeout=10)

    if response.status_code != 200:
        raise Exception("City not found or API error!")

    data = response.json()

    weather = data["weather"][0]["main"]

    # Temperature (2 decimal + °C)
    temp       = f"{data['main']['temp']:.2f} °C"
    feels_like = f"{data['main']['feels_like']:.2f} °C"
    temp_min   = f"{data['main']['temp_min']:.2f} °C"
    temp_max   = f"{data['main']['temp_max']:.2f} °C"

    humidity = data["main"]["humidity"]

    # Wind
    wind_speed = data["wind"]["speed"]

    # Sunrise & Sunset
    sunrise = datetime.fromtimestamp(data["sys"]["sunrise"]).strftime("%I:%M %p")
    sunset  = datetime.fromtimestamp(data["sys"]["sunset"]).strftime("%I:%M %p")

    # output
    print("=" * 35)
    print("        Weather Report")
    print("=" * 35)
    print("City:             ", location.capitalize())
    print("Weather:          ", weather)
    print("Temperature:      ", temp)
    print("Feels Like:        ", feels_like)
    print("Max Temperature:  ", temp_max)
    print("Min Temperature:  ", temp_min)
    print("Humidity:         ", humidity, "%")
    print("Wind Speed:        ", wind_speed, "m/s")
    print("Sunrise Time:      ", sunrise)
    print("Sunset Time:       ", sunset)
    print("=" * 35)

except requests.exceptions.Timeout:
    print("❌ Error: Network timeout. Please try again.")

except requests.exceptions.ConnectionError:
    print("❌ Error: No internet connection.")

except ValueError as ve:
    print("❌ Error:", ve)

except Exception as e:
    print("❌ Error:", e)