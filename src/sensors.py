import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import random

class SensorSimulator:
    """Simulates various sensors for the smart home"""
    
    def __init__(self):
        self.current_time = datetime.now()
        self.temperature_base = 20.0
        self.humidity_base = 45.0
        
    def get_temperature(self):
        """Simulate temperature sensor with seasonal variation"""
        # Add daily and random variation
        hour = self.current_time.hour
        daily_variation = 5 * np.sin((hour - 6) * np.pi / 12)
        random_variation = np.random.normal(0, 1)
        
        temperature = self.temperature_base + daily_variation + random_variation
        return max(0, min(40, temperature))
    
    def get_humidity(self):
        """Simulate humidity sensor"""
        hour = self.current_time.hour
        daily_variation = 15 * np.sin((hour - 12) * np.pi / 12)
        random_variation = np.random.normal(0, 5)
        
        humidity = self.humidity_base + daily_variation + random_variation
        return max(0, min(100, humidity))
    
    def get_occupancy(self):
        """Simulate occupancy detection"""
        hour = self.current_time.hour
        
        # Simulate typical daily occupancy patterns
        if 8 <= hour <= 9:  # Morning rush
            return random.randint(1, 4)
        elif 12 <= hour <= 13:  # Lunch time
            return random.randint(2, 5)
        elif 18 <= hour <= 21:  # Evening
            return random.randint(3, 6)
        elif 22 <= hour or hour <= 6:  # Night
            return random.randint(0, 2)
        else:  # Work hours
            return random.randint(0, 2)
    
    def get_light_level(self):
        """Simulate light sensor"""
        hour = self.current_time.hour
        
        # Simulate daylight cycle
        if 6 <= hour <= 18:
            daylight = 1000 * np.sin((hour - 6) * np.pi / 12)
        else:
            daylight = 0
        
        # Add cloud cover effect
        cloud_effect = random.uniform(0.5, 1.0)
        return max(0, daylight * cloud_effect)
    
    def get_motion_detected(self):
        """Simulate motion detection"""
        hour = self.current_time.hour
        
        # More likely to detect motion when people are active
        if 8 <= hour <= 22:
            if self.get_occupancy() > 0:
                return 1
        return 0
    
    def get_all_sensor_data(self):
        """Get all sensor readings"""
        return {
            'timestamp': self.current_time,
            'temperature': self.get_temperature(),
            'humidity': self.get_humidity(),
            'occupancy': self.get_occupancy(),
            'light_level': self.get_light_level(),
            'time_of_day': self.current_time.hour + self.current_time.minute / 60,
            'motion_detected': self.get_motion_detected()
        }
    
    def update_time(self, minutes=5):
        """Advance the simulation time"""
        self.current_time += timedelta(minutes=minutes)
        