# Weather Forecast Lab

This project prints a 5-day weather forecast for Minneapolis using the OpenWeatherMap API.

## Features
- Reads API key from environment variable (`WEATHER_KEY`)
- Fetches live weather forecast data from OpenWeatherMap
- Handles errors (missing API key, connection issues, invalid JSON)
- Logs developer messages to `weather_app.log`
- Prints a user-friendly 5-day forecast with:
  - Local timestamp
  - Temperature (°C)
  - Weather description
  - Wind speed

## How to Run

1. Set your OpenWeatherMap API key in PowerShell:

```powershell
$env:WEATHER_KEY="your_actual_api_key_here"
