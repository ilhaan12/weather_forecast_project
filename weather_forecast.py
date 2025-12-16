import os
import requests
from datetime import datetime
import logging


# Logging setup (developer messages)

logging.basicConfig(
    level=logging.DEBUG,
    filename='weather_app.log',  # developer log file
    filemode='w',
    format='%(levelname)s:%(message)s'
)


# Load API key from environment variable

try:
    api_key = os.environ['WEATHER_KEY']
except KeyError:
    logging.critical("API key not found in environment variables.")
    raise SystemExit("ERROR: WEATHER_KEY environment variable is not set.")


# Set location and units

lat = 44.97       # Minneapolis latitude
lon = -93.26      # Minneapolis longitude
units = 'metric'  # 'imperial' for Fahrenheit/mph


# Build API URL and request weather data

url = f'https://api.openweathermap.org/data/2.5/forecast?lat={lat}&lon={lon}&units={units}&appid={api_key}'

try:
    response = requests.get(url)

    # Debug: show what API returned
    print("HTTP status code:", response.status_code)
    print("API response snippet:", response.text[:500], "...\n")  # print first 500 chars

    response.raise_for_status()  # raise error if HTTP response is bad
    weather_forecast = response.json()
    logging.info("Weather data retrieved successfully.")

except requests.exceptions.HTTPError as e:
    logging.error(f"HTTP error: {e}")
    raise SystemExit("ERROR: Could not retrieve weather data (HTTP error).")
except requests.exceptions.RequestException as e:
    logging.error(f"Request failed: {e}")
    raise SystemExit("ERROR: Could not connect to weather API.")
except ValueError as e:
    logging.error(f"Invalid JSON: {e}")
    raise SystemExit("ERROR: Received invalid JSON from API.")


# Print user-friendly 5-day forecast

print(f"\n5-Day Weather Forecast for Minneapolis (every 3 hours, units={units})\n")

forecast_list = weather_forecast.get('list', [])
if not forecast_list:
    print("No forecast data available.")
    logging.warning("Forecast list is empty.")
else:
    logging.debug(f"Number of forecast entries: {len(forecast_list)}")
    for entry in forecast_list:
        timestamp = entry['dt']  # UNIX timestamp in UTC
        dt_local = datetime.fromtimestamp(timestamp)  # convert to local time
        temp = entry['main']['temp']
        description = entry['weather'][0]['description'].capitalize()
        wind_speed = entry['wind']['speed']

        print(f"{dt_local}: Temp={temp}°, {description}, Wind={wind_speed} m/s")
