"""
Weather App Project
==================

A command-line weather application using APIs and data processing.
This project demonstrates API calls, JSON handling, and data formatting.
"""

import json
import requests
from datetime import datetime, timedelta
import sys

class WeatherApp:
    """Weather application using OpenWeatherMap API."""
    
    def __init__(self, api_key=None):
        self.api_key = api_key
        self.base_url = "https://api.openweathermap.org/data/2.5/weather"
        self.forecast_url = "https://api.openweathermap.org/data/2.5/forecast"
        self.cache = {}
        self.cache_duration = timedelta(minutes=10)
    
    def get_weather(self, city, units="metric"):
        """Get current weather for a city."""
        # Check cache first
        cache_key = f"{city}_{units}"
        if cache_key in self.cache:
            cached_data = self.cache[cache_key]
            if datetime.now() - cached_data['timestamp'] < self.cache_duration:
                print(f"Using cached data for {city}")
                return cached_data['data']
        
        # Make API request
        params = {
            'q': city,
            'appid': self.api_key,
            'units': units
        }
        
        try:
            response = requests.get(self.base_url, params=params)
            response.raise_for_status()
            data = response.json()
            
            # Cache the result
            self.cache[cache_key] = {
                'data': data,
                'timestamp': datetime.now()
            }
            
            return data
            
        except requests.exceptions.RequestException as e:
            print(f"Error fetching weather: {e}")
            return None
        except json.JSONDecodeError as e:
            print(f"Error parsing weather data: {e}")
            return None
    
    def get_forecast(self, city, units="metric", days=5):
        """Get weather forecast for a city."""
        params = {
            'q': city,
            'appid': self.api_key,
            'units': units,
            'cnt': days * 8  # 8 forecasts per day (3-hour intervals)
        }
        
        try:
            response = requests.get(self.forecast_url, params=params)
            response.raise_for_status()
            data = response.json()
            return data
            
        except requests.exceptions.RequestException as e:
            print(f"Error fetching forecast: {e}")
            return None
        except json.JSONDecodeError as e:
            print(f"Error parsing forecast data: {e}")
            return None
    
    def format_current_weather(self, data):
        """Format current weather data for display."""
        if not data or 'main' not in data:
            return "Invalid weather data"
        
        main = data['main']
        weather = data['weather'][0] if data['weather'] else {}
        wind = data.get('wind', {})
        clouds = data.get('clouds', {})
        
        # Extract weather information
        temp = main.get('temp', 'N/A')
        feels_like = main.get('feels_like', 'N/A')
        humidity = main.get('humidity', 'N/A')
        pressure = main.get('pressure', 'N/A')
        description = weather.get('description', 'N/A')
        wind_speed = wind.get('speed', 'N/A')
        wind_dir = wind.get('deg', 'N/A')
        clouds_all = clouds.get('all', 'N/A')
        
        # Format output
        formatted = f"""
Weather for {data.get('name', 'Unknown')}
{'='*50}
Description: {description.title()}
Temperature: {temp}°C
Feels Like: {feels_like}°C
Humidity: {humidity}%
Pressure: {pressure} hPa
Wind: {wind_speed} m/s, Direction: {wind_dir}°
Clouds: {clouds_all}%
        """
        
        return formatted.strip()
    
    def format_forecast(self, data):
        """Format forecast data for display."""
        if not data or 'list' not in data:
            return "Invalid forecast data"
        
        forecasts = data['list']
        formatted = f"\n5-Day Weather Forecast for {data.get('city', {}).get('name', 'Unknown')}\n"
        formatted += "="*60 + "\n"
        
        # Group by day
        daily_forecasts = {}
        for forecast in forecasts:
            date_str = forecast['dt_txt'].split(' ')[0]
            if date_str not in daily_forecasts:
                daily_forecasts[date_str] = []
            daily_forecasts[date_str].append(forecast)
        
        # Display daily summaries
        for i, (date, day_forecasts) in enumerate(daily_forecasts.items()):
            if i >= 5:  # Limit to 5 days
                break
            
            # Calculate daily min/max
            temps = [f['main']['temp'] for f in day_forecasts]
            min_temp = min(temps)
            max_temp = max(temps)
            
            # Get weather descriptions
            descriptions = [f['weather'][0]['description'] for f in day_forecasts]
            main_weather = max(set(descriptions), key=descriptions.count)
            
            formatted += f"Day {i+1} ({date})\n"
            formatted += f"  Weather: {main_weather.title()}\n"
            formatted += f"  Temp: {min_temp:.1f}°C - {max_temp:.1f}°C\n"
            formatted += f"  Humidity: {day_forecasts[0]['main']['humidity']}%\n"
            formatted += f"  Wind: {day_forecasts[0]['wind']['speed']:.1f} m/s\n"
            formatted += "-"*60 + "\n"
        
        return formatted
    
    def save_weather_data(self, city, data, filename="weather_data.json"):
        """Save weather data to file."""
        try:
            with open(filename, 'w') as file:
                json.dump({
                    'city': city,
                    'data': data,
                    'timestamp': datetime.now().isoformat()
                }, file, indent=2)
            print(f"Weather data saved to {filename}")
        except Exception as e:
            print(f"Error saving weather data: {e}")
    
    def load_weather_data(self, filename="weather_data.json"):
        """Load weather data from file."""
        try:
            with open(filename, 'r') as file:
                data = json.load(file)
                print(f"Weather data loaded from {filename}")
                return data
        except FileNotFoundError:
            print(f"No saved weather data found in {filename}")
            return None
        except json.JSONDecodeError as e:
            print(f"Error parsing saved data: {e}")
            return None

class WeatherCLI:
    """Command-line interface for the weather app."""
    
    def __init__(self, api_key):
        self.app = WeatherApp(api_key)
        self.commands = {
            'current': self.get_current_weather,
            'forecast': self.get_forecast_weather,
            'save': self.save_weather,
            'load': self.load_saved_weather,
            'help': self.show_help,
            'exit': self.exit_app
        }
    
    def get_current_weather(self):
        """Get current weather for a city."""
        print("\n--- Current Weather ---")
        city = input("Enter city name: ").strip()
        if not city:
            print("City name is required!")
            return
        
        print("Units (metric/imperial):")
        units = input("Units [metric]: ").strip().lower()
        if units not in ['metric', 'imperial']:
            units = 'metric'
        
        weather_data = self.app.get_weather(city, units)
        if weather_data:
            formatted = self.app.format_current_weather(weather_data)
            print(formatted)
    
    def get_forecast_weather(self):
        """Get weather forecast for a city."""
        print("\n--- Weather Forecast ---")
        city = input("Enter city name: ").strip()
        if not city:
            print("City name is required!")
            return
        
        print("Units (metric/imperial):")
        units = input("Units [metric]: ").strip().lower()
        if units not in ['metric', 'imperial']:
            units = 'metric'
        
        forecast_data = self.app.get_forecast(city, units)
        if forecast_data:
            formatted = self.app.format_forecast(forecast_data)
            print(formatted)
    
    def save_weather(self):
        """Save current weather to file."""
        print("\n--- Save Weather ---")
        city = input("Enter city name: ").strip()
        if not city:
            print("City name is required!")
            return
        
        weather_data = self.app.get_weather(city)
        if weather_data:
            filename = input("Filename [weather_data.json]: ").strip()
            if not filename:
                filename = "weather_data.json"
            self.app.save_weather_data(city, weather_data, filename)
    
    def load_saved_weather(self):
        """Load and display saved weather."""
        print("\n--- Load Saved Weather ---")
        filename = input("Filename [weather_data.json]: ").strip()
        if not filename:
            filename = "weather_data.json"
        
        saved_data = self.app.load_weather_data(filename)
        if saved_data:
            city = saved_data.get('city', 'Unknown')
            weather_data = saved_data.get('data')
            timestamp = saved_data.get('timestamp')
            
            print(f"\nSaved weather data for {city}")
            print(f"Saved at: {timestamp}")
            formatted = self.app.format_current_weather(weather_data)
            print(formatted)
    
    def show_help(self):
        """Show help information."""
        print("\n=== Weather App Help ===")
        print("Available commands:")
        for cmd, desc in self.commands.items():
            if cmd != 'help':
                print(f"  {cmd:<10} - {desc.__doc__}")
        print("\nNotes:")
        print("- You need a free OpenWeatherMap API key")
        print("- Get your key at: https://openweathermap.org/api")
        print("- Set your API key as: WEATHER_API_KEY=your_key python weather_app.py")
        print("- Or pass it as an argument: python weather_app.py your_api_key")
    
    def exit_app(self):
        """Exit the application."""
        print("\nGoodbye!")
        return True
    
    def run(self):
        """Run the weather application."""
        print("=== Weather App ===")
        print("Type 'help' for available commands")
        
        while True:
            try:
                command = input("\n> ").strip().lower()
                
                if command in self.commands:
                    should_exit = self.commands[command]()
                    if should_exit:
                        break
                else:
                    print(f"Unknown command: {command}")
                    print("Type 'help' for available commands")
            
            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
            except EOFError:
                print("\n\nGoodbye!")
                break

def get_api_key():
    """Get API key from environment or user input."""
    import os
    
    # Try to get from environment variable
    api_key = os.getenv('WEATHER_API_KEY')
    if api_key:
        print("Using API key from environment variable")
        return api_key
    
    # Try to get from command line argument
    if len(sys.argv) > 1:
        print("Using API key from command line argument")
        return sys.argv[1]
    
    # Prompt user for API key
    print("No API key found in environment or command line")
    print("Get your free API key at: https://openweathermap.org/api")
    api_key = input("Enter your OpenWeatherMap API key: ").strip()
    
    if api_key:
        print("API key set for this session")
        return api_key
    else:
        print("API key is required to use this application")
        return None

if __name__ == "__main__":
    # Get API key
    api_key = get_api_key()
    if not api_key:
        sys.exit(1)
    
    # Run the CLI
    cli = WeatherCLI(api_key)
    cli.run()
    
    # Clean up
    import os
    for file in ["weather_data.json", "enhanced_todos.json"]:
        if os.path.exists(file):
            os.remove(file)
            print(f"Cleaned up: {file}")
