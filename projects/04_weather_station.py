"""
Weather Station Data Logger
==========================

A weather station that collects and analyzes weather data.
Demonstrates data collection, analysis, and file handling.

Features:
- Record temperature, humidity, pressure
- Calculate statistics
- Data filtering by date range
- JSON persistence
"""

import json
import os
import datetime
import random

class WeatherReading:
    """Individual weather reading."""
    
    def __init__(self, temperature, humidity, pressure, timestamp=None):
        self.temperature = temperature
        self.humidity = humidity
        self.pressure = pressure
        self.timestamp = timestamp or datetime.datetime.now()
    
    def to_dict(self):
        """Convert reading to dictionary."""
        return {
            'temperature': self.temperature,
            'humidity': self.humidity,
            'pressure': self.pressure,
            'timestamp': self.timestamp.isoformat()
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create reading from dictionary."""
        return cls(
            data['temperature'],
            data['humidity'],
            data['pressure'],
            datetime.datetime.fromisoformat(data['timestamp'])
        )
    
    def __str__(self):
        return f"{self.timestamp.strftime('%Y-%m-%d %H:%M')} - {self.temperature}°C, {self.humidity}% RH, {self.pressure} hPa"

class WeatherStation:
    """Weather station data logger."""
    
    def __init__(self, location="Unknown", filename="weather_data.json"):
        self.location = location
        self.filename = filename
        self.readings = []
        self.load_readings()
    
    def add_reading(self, temperature, humidity, pressure):
        """Add a new weather reading."""
        reading = WeatherReading(temperature, humidity, pressure)
        self.readings.append(reading)
        self.save_readings()
        print(f"Reading added: {reading}")
        return reading
    
    def get_readings(self, limit=None, start_date=None, end_date=None):
        """Get readings with optional filtering."""
        filtered = self.readings
        
        if start_date:
            filtered = [r for r in filtered if r.timestamp >= start_date]
        
        if end_date:
            filtered = [r for r in filtered if r.timestamp <= end_date]
        
        if limit:
            filtered = filtered[-limit:]
        
        return filtered
    
    def get_statistics(self, days=7):
        """Calculate weather statistics."""
        end_date = datetime.datetime.now()
        start_date = end_date - datetime.timedelta(days=days)
        
        recent = self.get_readings(start_date=start_date, end_date=end_date)
        
        if not recent:
            return None
        
        temps = [r.temperature for r in recent]
        humidities = [r.humidity for r in recent]
        pressures = [r.pressure for r in recent]
        
        return {
            'period': f"Last {days} days",
            'readings_count': len(recent),
            'temperature': {
                'avg': sum(temps) / len(temps),
                'min': min(temps),
                'max': max(temps)
            },
            'humidity': {
                'avg': sum(humidities) / len(humidities),
                'min': min(humidities),
                'max': max(humidities)
            },
            'pressure': {
                'avg': sum(pressures) / len(pressures),
                'min': min(pressures),
                'max': max(pressures)
            }
        }
    
    def save_readings(self):
        """Save readings to file."""
        data = [reading.to_dict() for reading in self.readings]
        with open(self.filename, 'w') as file:
            json.dump(data, file, indent=2)
    
    def load_readings(self):
        """Load readings from file."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as file:
                    data = json.load(file)
                    self.readings = [WeatherReading.from_dict(r) for r in data]
            except (json.JSONDecodeError, KeyError):
                print("Error loading weather data!")
                self.readings = []
        else:
            self.readings = []

def generate_sample_data(station, days=7):
    """Generate sample weather data for testing."""
    print(f"Generating {days} days of sample data...")
    
    base_date = datetime.datetime.now() - datetime.timedelta(days=days)
    
    for day in range(days):
        for hour in range(0, 24, 6):  # Every 6 hours
            timestamp = base_date + datetime.timedelta(days=day, hours=hour)
            
            # Generate realistic weather data
            temp = random.uniform(15, 30)  # 15-30°C
            humidity = random.uniform(40, 80)  # 40-80%
            pressure = random.uniform(1000, 1020)  # 1000-1020 hPa
            
            station.add_reading(temp, humidity, pressure)

def main():
    """Main function to run the weather station."""
    station = WeatherStation("New York City")
    
    # Generate sample data
    generate_sample_data(station, days=7)
    
    # Show recent readings
    print(f"\nRecent readings from {station.location}:")
    recent = station.get_readings(limit=5)
    for reading in recent:
        print(f"  {reading}")
    
    # Show statistics
    stats = station.get_statistics(days=7)
    if stats:
        print(f"\nWeather Statistics ({stats['period']}):")
        print(f"  Readings: {stats['readings_count']}")
        print(f"  Temperature: Avg {stats['temperature']['avg']:.1f}°C, "
              f"Min {stats['temperature']['min']:.1f}°C, "
              f"Max {stats['temperature']['max']:.1f}°C")
        print(f"  Humidity: Avg {stats['humidity']['avg']:.1f}%, "
              f"Min {stats['humidity']['min']:.1f}%, "
              f"Max {stats['humidity']['max']:.1f}%")
        print(f"  Pressure: Avg {stats['pressure']['avg']:.1f} hPa, "
              f"Min {stats['pressure']['min']:.1f} hPa, "
              f"Max {stats['pressure']['max']:.1f} hPa")
    
    # Interactive mode
    print(f"\nInteractive mode - Enter weather data:")
    print("Format: temperature humidity pressure (e.g., 25 65 1015)")
    print("Enter 'quit' to exit")
    
    while True:
        try:
            user_input = input("Weather reading> ").strip()
            
            if user_input.lower() == 'quit':
                print("Goodbye!")
                break
            
            parts = user_input.split()
            if len(parts) == 3:
                temp = float(parts[0])
                humidity = float(parts[1])
                pressure = float(parts[2])
                
                # Validate ranges
                if -50 <= temp <= 60 and 0 <= humidity <= 100 and 800 <= pressure <= 1200:
                    station.add_reading(temp, humidity, pressure)
                else:
                    print("Invalid ranges! Temp: -50 to 60°C, Humidity: 0-100%, Pressure: 800-1200 hPa")
            else:
                print("Invalid format! Use: temperature humidity pressure")
        
        except ValueError:
            print("Invalid numbers! Use: temperature humidity pressure")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break

if __name__ == "__main__":
    main()
