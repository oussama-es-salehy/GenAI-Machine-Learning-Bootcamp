from pyowm import OWM
from pyowm.utils.config import get_default_config
from datetime import datetime

def get_weather_by_city():
    config_dict = get_default_config()
    config_dict['language'] = 'en'
    API_KEY = "YOUR_API_KEY_HERE"
    owm = OWM(API_KEY, config_dict)
    mgr = owm.weather_manager()
    city = input("Enter a city name: ").strip()
    try:
        observation = mgr.weather_at_place(city)
        weather = observation.weather
        temp = weather.temperature('celsius')['temp']
        wind = weather.wind()
        humidity = weather.humidity
        status = weather.detailed_status
        sunrise = datetime.fromtimestamp(weather.sunrise_time()).strftime("%H:%M:%S")
        sunset = datetime.fromtimestamp(weather.sunset_time()).strftime("%H:%M:%S")
        print(f"\n Weather in {city}")
        print(f"Condition: {status}")
        print(f"Temperature: {temp}°C")
        print(f"Humidity: {humidity}%")
        print(f"Wind: {wind}")
        print(f" Sunrise: {sunrise}")
        print(f" Sunset: {sunset}")
        air_pollution = mgr.air_pollution_at_place(city)
        air_quality = air_pollution.aqi
        print(f" Air Quality Index: {air_quality}")
    except Exception as e:
        print(" Error retrieving weather data:", e)

def get_forecast_by_city():
    config_dict = get_default_config()
    config_dict['language'] = 'en'
    API_KEY = "YOUR_API_KEY_HERE"
    owm = OWM(API_KEY, config_dict)
    mgr = owm.weather_manager()
    city = input("Enter a city for 5-day forecast: ").strip()
    try:
        forecast = mgr.forecast_at_place(city, '3h').forecast
        print(f"\n 5-Day / 3-Hour Forecast for {city}")
        for weather in forecast:
            time = weather.reference_time('iso')
            temp = weather.temperature('celsius')['temp']
            status = weather.detailed_status
            print(f"{time} - {status}, {temp}°C")
    except Exception as e:
        print(" Error retrieving forecast:", e)

def main():
    while True:
        print("\n=== WEATHER APP ===")
        print("1. Current Weather")
        print("2. 5-Day Forecast")
        print("3. Quit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            get_weather_by_city()
        elif choice == "2":
            get_forecast_by_city()
        elif choice == "3":
            print("Goodbye! ")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
