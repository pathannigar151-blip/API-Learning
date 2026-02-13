# input -> location 

# Ahemdabad -> 22
import requests

API_KEY = '78a7bd729f77d7e3e437d87e2bc6d002'


location = input("Please provide the city name: ").lower()

ENDPOINT_GEO = f"http://api.openweathermap.org/geo/1.0/direct?q={location}&limit=5&appid={API_KEY}"

response = requests.get(ENDPOINT_GEO)
city_data = (response.json())[0]

lat  = city_data["lat"]
lon = city_data["lon"]

print(lat,lon)

ENDPOINT_WEATHER = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}"

response = requests.get(ENDPOINT_WEATHER)
data = response.json()

weather = data["weather"][0]["main"]
temp = data["main"]["temp"] - 273
feels_like = data["main"]["feels_like"] - 273
temp_min = data["main"]["temp_min"] - 273
temp_max = data["main"]["temp_max"] - 273
humidity = data["main"]["humidity"]

print("=" * 25)
print("Weather Report")
print("city:             ", location)
print("waether:          ", weather)
print("temp:             ", temp)
print("max:              ", temp_max)
print("min:              ", temp_min)
print("humidity:         ", humidity)
print("=" * 25)