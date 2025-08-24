import requests
import smtplib

api_key = "dad51d9197a6bc32ac18a4d7fe079a48"

parameters = {
    "lat": -4.441931,
    "lon": 15.266293,
    "appid": api_key,
    "cnt": 12,
}

response = requests.get(url="https://api.openweathermap.org/data/2.5/forecast", params=parameters)
response.raise_for_status()
weather_data = response.json()
print(weather_data)

forecast = weather_data["list"][0]["weather"][0]["id"]

twelve_hour_forecast = [item["weather"][0]["id"] for item in weather_data["list"]]

will_rain = False
for forecast in twelve_hour_forecast:
    if forecast < 700:
        will_rain = True
if will_rain:
    print("Bring an umbrella")

