import requests

access_key = 'bde55369b7a285e2d064b122e350d2c8'
api_url = f'https://api.weatherstack.com/current?access_key={access_key}&query=New York'

def fetch_data():
    try:
        response = requests.get(api_url)
        response.raise_for_status()
        print('Fetched successfully')
        print(response.json())
        return response.json()
    except requests.exceptions.RequestException as e:
        print('An error occured', e)
        raise

# fetch_data()

def mock_weather_data():
   data =  {'request': {'type': 'City', 'query': 'New York, United States of America', 'language': 'en', 'unit': 'm'}, 'location': {'name': 'New York', 'country': 'United States of America', 'region': 'New York', 'lat': '40.714', 'lon': '-74.006', 'timezone_id': 'America/New_York', 'localtime': '2025-11-07 03:10', 'localtime_epoch': 1762485000, 'utc_offset': '-5.0'}, 'current': {'observation_time': '08:10 AM', 'temperature': 5, 'weather_code': 113, 'weather_icons': ['https://cdn.worldweatheronline.com/images/wsymbols01_png_64/wsymbol_0008_clear_sky_night.png'], 'weather_descriptions': ['Clear '], 'astro': {'sunrise': '06:34 AM', 'sunset': '04:45 PM', 'moonrise': '06:13 PM', 'moonset': '09:24 AM', 'moon_phase': 'Waning Gibbous', 'moon_illumination': 97}, 'air_quality': {'co': '629.85', 'no2': '59.35', 'o3': '3', 'so2': '11.75', 'pm2_5': '20.85', 'pm10': '21.05', 'us-epa-index': '2', 'gb-defra-index': '2'}, 'wind_speed': 4, 'wind_degree': 260, 'wind_dir': 'W', 'pressure': 1021, 'precip': 0, 'humidity': 55, 'cloudcover': 0, 'feelslike': 5, 'uv_index': 0, 'visibility': 16, 'is_day': 'no'}}
   print(data)
   return data

mock_weather_data()