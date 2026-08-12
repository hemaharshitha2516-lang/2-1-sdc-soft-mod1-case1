import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.fuzzy_controller import FuzzyClimateController, SmartLightingController

def test_climate_controller():
    """Test the climate controller with various inputs"""
    controller = FuzzyClimateController()
    
    test_cases = [
        (15, 40, 0),   # Cold, empty
        (35, 80, 4),   # Hot, humid, crowded
        (22, 50, 2),   # Comfortable, medium occupancy
        (28, 70, 3),   # Warm, humid
        (10, 60, 1),   # Cold, low occupancy
    ]
    
    print("🧪 Testing Climate Controller")
    print("-" * 40)
    
    for temp, hum, occ in test_cases:
        result = controller.control(temp, hum, occ)
        print(f"Input: Temp={temp}°C, Humidity={hum}%, Occupancy={occ}")
        print(f"Output: Heating={result['heating']:.1f}%, "
              f"Cooling={result['cooling']:.1f}%, "
              f"Fan={result['fan_speed']:.1f}%")
        print("-" * 40)
    
    # Visualize membership functions
    controller.visualize_membership_functions()

def test_lighting_controller():
    """Test the lighting controller with various inputs"""
    controller = SmartLightingController()
    
    test_cases = [
        (50, 23, 0),   # Dark, night, no motion
        (50, 23, 1),   # Dark, night, motion
        (300, 10, 1),  # Dim, morning, motion
        (800, 14, 1),  # Bright, afternoon, motion
        (100, 20, 1),  # Dim, evening, motion
    ]
    
    print("\n🧪 Testing Lighting Controller")
    print("-" * 40)
    
    for light, time, motion in test_cases:
        result = controller.control(light, time, motion)
        print(f"Input: Light={light}lux, Time={time}h, Motion={motion}")
        print(f"Output: Brightness={result:.1f}%")
        print("-" * 40)
    
    # Visualize membership functions
    controller.visualize_membership_functions()

if __name__ == "__main__":
    test_climate_controller()
    test_lighting_controller()
    