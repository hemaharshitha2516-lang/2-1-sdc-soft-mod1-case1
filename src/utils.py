import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
import json
import os

class DataLogger:
    """Log sensor and control data"""
    
    def __init__(self, filename='data/sensor_data.csv'):
        self.filename = filename
        
        # Create data directory if it doesn't exist
        os.makedirs(os.path.dirname(filename) if os.path.dirname(filename) else '.', exist_ok=True)
        
        # Create file with headers if it doesn't exist
        if not os.path.exists(filename):
            df = pd.DataFrame(columns=[
                'timestamp', 'temperature', 'humidity', 'occupancy',
                'light_level', 'time_of_day', 'motion_detected',
                'heating', 'cooling', 'fan_speed', 'brightness'
            ])
            df.to_csv(filename, index=False)
    
    def log(self, sensor_data, control_data, lighting_data):
        """Log data to CSV"""
        row = {
            'timestamp': sensor_data['timestamp'],
            'temperature': sensor_data['temperature'],
            'humidity': sensor_data['humidity'],
            'occupancy': sensor_data['occupancy'],
            'light_level': sensor_data['light_level'],
            'time_of_day': sensor_data['time_of_day'],
            'motion_detected': sensor_data['motion_detected'],
            'heating': control_data['heating'],
            'cooling': control_data['cooling'],
            'fan_speed': control_data['fan_speed'],
            'brightness': lighting_data
        }
        
        # Append to CSV
        df = pd.DataFrame([row])
        df.to_csv(self.filename, mode='a', header=False, index=False)
    
    def get_data(self):
        """Retrieve all logged data"""
        return pd.read_csv(self.filename)
    
    def plot_data(self, start_time=None, end_time=None):
        """Plot logged data"""
        df = self.get_data()
        
        if df.empty:
            print("No data to plot")
            return
        
        if start_time:
            df = df[df['timestamp'] >= start_time]
        if end_time:
            df = df[df['timestamp'] <= end_time]
        
        if df.empty:
            print("No data in selected time range")
            return
        
        fig, axes = plt.subplots(3, 2, figsize=(15, 12))
        
        # Plot temperature
        axes[0, 0].plot(df['timestamp'], df['temperature'], 'r-', label='Temperature')
        axes[0, 0].set_ylabel('Temperature (°C)')
        axes[0, 0].set_title('Temperature')
        axes[0, 0].grid(True)
        axes[0, 0].tick_params(axis='x', rotation=45)
        
        # Plot humidity
        axes[0, 1].plot(df['timestamp'], df['humidity'], 'b-', label='Humidity')
        axes[0, 1].set_ylabel('Humidity (%)')
        axes[0, 1].set_title('Humidity')
        axes[0, 1].grid(True)
        axes[0, 1].tick_params(axis='x', rotation=45)
        
        # Plot occupancy
        axes[1, 0].plot(df['timestamp'], df['occupancy'], 'g-', label='Occupancy')
        axes[1, 0].set_ylabel('Occupancy (people)')
        axes[1, 0].set_title('Occupancy')
        axes[1, 0].grid(True)
        axes[1, 0].tick_params(axis='x', rotation=45)
        
        # Plot HVAC control
        axes[1, 1].plot(df['timestamp'], df['heating'], 'r-', label='Heating')
        axes[1, 1].plot(df['timestamp'], df['cooling'], 'b-', label='Cooling')
        axes[1, 1].plot(df['timestamp'], df['fan_speed'], 'g-', label='Fan')
        axes[1, 1].set_ylabel('Control Level (%)')
        axes[1, 1].set_title('HVAC Control')
        axes[1, 1].legend()
        axes[1, 1].grid(True)
        axes[1, 1].tick_params(axis='x', rotation=45)
        
        # Plot lighting
        axes[2, 0].plot(df['timestamp'], df['light_level'], 'y-', label='Light Level')
        axes[2, 0].set_ylabel('Light Level (lux)')
        axes[2, 0].set_title('Ambient Light')
        axes[2, 0].grid(True)
        axes[2, 0].tick_params(axis='x', rotation=45)
        
        axes[2, 1].plot(df['timestamp'], df['brightness'], 'm-', label='Brightness')
        axes[2, 1].set_ylabel('Brightness (%)')
        axes[2, 1].set_title('Lighting Control')
        axes[2, 1].grid(True)
        axes[2, 1].tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        plt.show()
        