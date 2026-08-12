import time
import sys
import os
from datetime import datetime, timedelta

# Add src directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from fuzzy_controller import FuzzyClimateController, SmartLightingController
from sensors import SensorSimulator
from actuators import HVACSystem, Light
from utils import DataLogger  # This should work now

class SmartHomeSystem:
    """Main Smart Home Automation System"""
    
    def __init__(self):
        print("🏠 Initializing Smart Home System...")
        
        # Initialize components
        self.climate_controller = FuzzyClimateController()
        self.lighting_controller = SmartLightingController()
        self.sensors = SensorSimulator()
        self.hvac = HVACSystem()
        self.light = Light()
        self.logger = DataLogger()
        
        print("✅ Smart Home System initialized successfully!")
        print("=" * 50)
    
    def run_simulation(self, duration_minutes=60, step_minutes=5):
        """
        Run the smart home simulation
        
        Args:
            duration_minutes (int): Total simulation duration in minutes
            step_minutes (int): Time step in minutes
        """
        steps = duration_minutes // step_minutes
        print(f"🔄 Running simulation for {duration_minutes} minutes...")
        print("=" * 50)
        
        for step in range(steps):
            # Get sensor data
            sensor_data = self.sensors.get_all_sensor_data()
            
            # Climate control
            climate_output = self.climate_controller.control(
                temperature=sensor_data['temperature'],
                humidity=sensor_data['humidity'],
                occupancy=sensor_data['occupancy']
            )
            
            # Lighting control
            brightness = self.lighting_controller.control(
                light_level=sensor_data['light_level'],
                time_of_day=sensor_data['time_of_day'],
                motion_detected=sensor_data['motion_detected']
            )
            
            # Apply controls
            self.hvac.apply_control(
                heating=climate_output['heating'],
                cooling=climate_output['cooling'],
                fan_speed=climate_output['fan_speed']
            )
            
            self.light.set_brightness(brightness)
            
            # Log data
            self.logger.log(sensor_data, climate_output, brightness)
            
            # Display status
            self._display_status(sensor_data, climate_output, brightness)
            
            # Advance time
            self.sensors.update_time(step_minutes)
            time.sleep(0.5)  # Small delay for simulation realism
        
        print("\n✅ Simulation complete!")
        print("📊 Data logged to:", self.logger.filename)
        
        # Visualize results
        try:
            self.logger.plot_data()
        except Exception as e:
            print(f"⚠️  Visualization error: {e}")
    
    def _display_status(self, sensor_data, climate_output, brightness):
        """Display current system status"""
        print(f"\n⏰ Time: {sensor_data['timestamp'].strftime('%H:%M:%S')}")
        print(f"🌡️  Temperature: {sensor_data['temperature']:.1f}°C")
        print(f"💧 Humidity: {sensor_data['humidity']:.1f}%")
        print(f"👤 Occupancy: {sensor_data['occupancy']} people")
        print(f"☀️  Light Level: {sensor_data['light_level']:.0f} lux")
        
        print("\n🎛️  Climate Control:")
        print(f"  🔥 Heating: {climate_output['heating']:.0f}%")
        print(f"  ❄️  Cooling: {climate_output['cooling']:.0f}%")
        print(f"  💨 Fan Speed: {climate_output['fan_speed']:.0f}%")
        
        print(f"\n💡 Lighting: {brightness:.0f}%")
        print("-" * 40)

def main():
    """Main function to run the smart home simulation"""
    
    print("=" * 50)
    print("🏠 SMART HOME AUTOMATION SYSTEM")
    print("Using Fuzzy Logic and Soft Computing")
    print("=" * 50)
    
    # Create and run smart home system
    smart_home = SmartHomeSystem()
    
    # Run simulation for 2 hours with 5-minute steps
    smart_home.run_simulation(duration_minutes=120, step_minutes=5)

if __name__ == "__main__":
    main()
    