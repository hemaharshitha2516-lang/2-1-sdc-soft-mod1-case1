import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

class FuzzyClimateController:
    """Fuzzy Logic Controller for Smart Home Climate Control"""
    
    def __init__(self):
        # Define input variables
        self.temperature = ctrl.Antecedent(np.arange(0, 41, 1), 'temperature')
        self.humidity = ctrl.Antecedent(np.arange(0, 101, 1), 'humidity')
        self.occupancy = ctrl.Antecedent(np.arange(0, 6, 1), 'occupancy')
        
        # Define output variables
        self.heating = ctrl.Consequent(np.arange(0, 101, 1), 'heating')
        self.cooling = ctrl.Consequent(np.arange(0, 101, 1), 'cooling')
        self.fan_speed = ctrl.Consequent(np.arange(0, 101, 1), 'fan_speed')
        
        # Define membership functions
        self._define_membership_functions()
        
        # Define rules
        self._define_rules()
        
        # Create control system
        self.system = ctrl.ControlSystem(self.rules)
        self.simulator = ctrl.ControlSystemSimulation(self.system)
        
    def _define_membership_functions(self):
        """Define fuzzy sets for input and output variables"""
        
        # Temperature membership functions
        self.temperature['cold'] = fuzz.trimf(self.temperature.universe, [0, 0, 15])
        self.temperature['cool'] = fuzz.trimf(self.temperature.universe, [10, 18, 25])
        self.temperature['comfortable'] = fuzz.trimf(self.temperature.universe, [20, 24, 28])
        self.temperature['warm'] = fuzz.trimf(self.temperature.universe, [25, 30, 35])
        self.temperature['hot'] = fuzz.trimf(self.temperature.universe, [30, 40, 40])
        
        # Humidity membership functions
        self.humidity['dry'] = fuzz.trimf(self.humidity.universe, [0, 0, 30])
        self.humidity['comfortable'] = fuzz.trimf(self.humidity.universe, [20, 45, 60])
        self.humidity['humid'] = fuzz.trimf(self.humidity.universe, [50, 70, 85])
        self.humidity['very_humid'] = fuzz.trimf(self.humidity.universe, [75, 100, 100])
        
        # Occupancy membership functions
        self.occupancy['empty'] = fuzz.trimf(self.occupancy.universe, [0, 0, 1])
        self.occupancy['low'] = fuzz.trimf(self.occupancy.universe, [0, 2, 3])
        self.occupancy['medium'] = fuzz.trimf(self.occupancy.universe, [2, 3, 4])
        self.occupancy['high'] = fuzz.trimf(self.occupancy.universe, [3, 5, 5])
        
        # Heating output membership functions
        self.heating['off'] = fuzz.trimf(self.heating.universe, [0, 0, 20])
        self.heating['low'] = fuzz.trimf(self.heating.universe, [10, 30, 50])
        self.heating['medium'] = fuzz.trimf(self.heating.universe, [30, 50, 70])
        self.heating['high'] = fuzz.trimf(self.heating.universe, [60, 80, 100])
        self.heating['max'] = fuzz.trimf(self.heating.universe, [80, 100, 100])
        
        # Cooling output membership functions
        self.cooling['off'] = fuzz.trimf(self.cooling.universe, [0, 0, 20])
        self.cooling['low'] = fuzz.trimf(self.cooling.universe, [10, 30, 50])
        self.cooling['medium'] = fuzz.trimf(self.cooling.universe, [30, 50, 70])
        self.cooling['high'] = fuzz.trimf(self.cooling.universe, [60, 80, 100])
        self.cooling['max'] = fuzz.trimf(self.cooling.universe, [80, 100, 100])
        
        # Fan speed membership functions
        self.fan_speed['off'] = fuzz.trimf(self.fan_speed.universe, [0, 0, 20])
        self.fan_speed['low'] = fuzz.trimf(self.fan_speed.universe, [10, 30, 50])
        self.fan_speed['medium'] = fuzz.trimf(self.fan_speed.universe, [30, 50, 70])
        self.fan_speed['high'] = fuzz.trimf(self.fan_speed.universe, [60, 80, 100])
        self.fan_speed['max'] = fuzz.trimf(self.fan_speed.universe, [80, 100, 100])
        
    def _define_rules(self):
        """Define fuzzy rules for the controller"""
        
        # Heating rules
        rule1 = ctrl.Rule(self.temperature['cold'] & self.occupancy['empty'], 
                         self.heating['low'])
        rule2 = ctrl.Rule(self.temperature['cold'] & self.occupancy['low'], 
                         self.heating['medium'])
        rule3 = ctrl.Rule(self.temperature['cold'] & self.occupancy['high'], 
                         self.heating['high'])
        rule4 = ctrl.Rule(self.temperature['cool'] & self.occupancy['empty'], 
                         self.heating['off'])
        rule5 = ctrl.Rule(self.temperature['cool'] & self.occupancy['high'], 
                         self.heating['low'])
        rule6 = ctrl.Rule(self.temperature['comfortable'], self.heating['off'])
        rule7 = ctrl.Rule(self.temperature['warm'], self.heating['off'])
        rule8 = ctrl.Rule(self.temperature['hot'], self.heating['off'])
        
        # Cooling rules
        rule9 = ctrl.Rule(self.temperature['hot'] & self.occupancy['high'], 
                         self.cooling['max'])
        rule10 = ctrl.Rule(self.temperature['hot'] & self.occupancy['low'], 
                          self.cooling['high'])
        rule11 = ctrl.Rule(self.temperature['hot'] & self.occupancy['empty'], 
                          self.cooling['medium'])
        rule12 = ctrl.Rule(self.temperature['warm'] & self.occupancy['high'], 
                          self.cooling['high'])
        rule13 = ctrl.Rule(self.temperature['warm'] & self.occupancy['low'], 
                          self.cooling['medium'])
        rule14 = ctrl.Rule(self.temperature['warm'] & self.occupancy['empty'], 
                          self.cooling['low'])
        rule15 = ctrl.Rule(self.temperature['comfortable'], self.cooling['off'])
        rule16 = ctrl.Rule(self.temperature['cold'], self.cooling['off'])
        
        # Fan speed rules (based on temperature and humidity)
        rule17 = ctrl.Rule(self.humidity['very_humid'] & self.temperature['hot'], 
                          self.fan_speed['max'])
        rule18 = ctrl.Rule(self.humidity['humid'] & self.temperature['warm'], 
                          self.fan_speed['high'])
        rule19 = ctrl.Rule(self.humidity['comfortable'] & self.temperature['warm'], 
                          self.fan_speed['medium'])
        rule20 = ctrl.Rule(self.humidity['dry'] & self.temperature['cold'], 
                          self.fan_speed['off'])
        rule21 = ctrl.Rule(self.humidity['comfortable'] & self.temperature['comfortable'], 
                          self.fan_speed['low'])
        rule22 = ctrl.Rule(self.humidity['very_humid'] & self.temperature['comfortable'], 
                          self.fan_speed['medium'])
        
        self.rules = [rule1, rule2, rule3, rule4, rule5, rule6, rule7, rule8,
                     rule9, rule10, rule11, rule12, rule13, rule14, rule15, rule16,
                     rule17, rule18, rule19, rule20, rule21, rule22]
    
    def control(self, temperature, humidity, occupancy):
        """
        Compute control outputs based on sensor inputs
        
        Args:
            temperature (float): Temperature in Celsius
            humidity (float): Humidity percentage
            occupancy (int): Number of people in the room
        
        Returns:
            dict: Control outputs (heating, cooling, fan_speed)
        """
        self.simulator.input['temperature'] = temperature
        self.simulator.input['humidity'] = humidity
        self.simulator.input['occupancy'] = occupancy
        
        try:
            self.simulator.compute()
            
            return {
                'heating': self.simulator.output['heating'],
                'cooling': self.simulator.output['cooling'],
                'fan_speed': self.simulator.output['fan_speed']
            }
        except Exception as e:
            print(f"Error in fuzzy control: {e}")
            return {
                'heating': 0,
                'cooling': 0,
                'fan_speed': 0
            }
    
    def visualize_membership_functions(self):
        """Visualize the membership functions"""
        fig, axes = plt.subplots(2, 3, figsize=(15, 10))
        
        self.temperature.view(ax=axes[0, 0])
        self.humidity.view(ax=axes[0, 1])
        self.occupancy.view(ax=axes[0, 2])
        self.heating.view(ax=axes[1, 0])
        self.cooling.view(ax=axes[1, 1])
        self.fan_speed.view(ax=axes[1, 2])
        
        plt.tight_layout()
        plt.show()


class SmartLightingController:
    """Fuzzy Logic Controller for Smart Home Lighting"""
    
    def __init__(self):
        # Define input variables
        self.light_level = ctrl.Antecedent(np.arange(0, 1001, 1), 'light_level')
        self.time_of_day = ctrl.Antecedent(np.arange(0, 24, 1), 'time_of_day')
        self.motion_detected = ctrl.Antecedent(np.arange(0, 2, 1), 'motion_detected')
        
        # Define output variable
        self.brightness = ctrl.Consequent(np.arange(0, 101, 1), 'brightness')
        
        # Define membership functions
        self._define_membership_functions()
        
        # Define rules
        self._define_rules()
        
        # Create control system
        self.system = ctrl.ControlSystem(self.rules)
        self.simulator = ctrl.ControlSystemSimulation(self.system)
    
    def _define_membership_functions(self):
        """Define fuzzy sets for lighting controller"""
        
        # Light level membership functions
        self.light_level['dark'] = fuzz.trimf(self.light_level.universe, [0, 0, 200])
        self.light_level['dim'] = fuzz.trimf(self.light_level.universe, [100, 300, 500])
        self.light_level['moderate'] = fuzz.trimf(self.light_level.universe, [300, 500, 700])
        self.light_level['bright'] = fuzz.trimf(self.light_level.universe, [600, 800, 1000])
        self.light_level['very_bright'] = fuzz.trimf(self.light_level.universe, [800, 1000, 1000])
        
        # Time of day membership functions
        self.time_of_day['night'] = fuzz.trimf(self.time_of_day.universe, [0, 0, 6])
        self.time_of_day['morning'] = fuzz.trimf(self.time_of_day.universe, [5, 8, 12])
        self.time_of_day['afternoon'] = fuzz.trimf(self.time_of_day.universe, [10, 14, 18])
        self.time_of_day['evening'] = fuzz.trimf(self.time_of_day.universe, [17, 20, 24])
        
        # Motion detected membership functions
        self.motion_detected['no'] = fuzz.trimf(self.motion_detected.universe, [0, 0, 0.5])
        self.motion_detected['yes'] = fuzz.trimf(self.motion_detected.universe, [0.5, 1, 1])
        
        # Brightness output membership functions
        self.brightness['off'] = fuzz.trimf(self.brightness.universe, [0, 0, 20])
        self.brightness['low'] = fuzz.trimf(self.brightness.universe, [10, 30, 50])
        self.brightness['medium'] = fuzz.trimf(self.brightness.universe, [30, 50, 70])
        self.brightness['high'] = fuzz.trimf(self.brightness.universe, [60, 80, 100])
        self.brightness['max'] = fuzz.trimf(self.brightness.universe, [80, 100, 100])
    
    def _define_rules(self):
        """Define fuzzy rules for lighting controller"""
        
        rule1 = ctrl.Rule(self.motion_detected['no'], self.brightness['off'])
        rule2 = ctrl.Rule(self.motion_detected['yes'] & self.light_level['dark'] & self.time_of_day['night'], 
                         self.brightness['max'])
        rule3 = ctrl.Rule(self.motion_detected['yes'] & self.light_level['dark'] & self.time_of_day['evening'], 
                         self.brightness['high'])
        rule4 = ctrl.Rule(self.motion_detected['yes'] & self.light_level['dim'] & self.time_of_day['morning'], 
                         self.brightness['medium'])
        rule5 = ctrl.Rule(self.motion_detected['yes'] & self.light_level['moderate'], 
                         self.brightness['low'])
        rule6 = ctrl.Rule(self.motion_detected['yes'] & self.light_level['bright'], 
                         self.brightness['off'])
        rule7 = ctrl.Rule(self.motion_detected['yes'] & self.light_level['dim'] & self.time_of_day['afternoon'], 
                         self.brightness['medium'])
        rule8 = ctrl.Rule(self.motion_detected['yes'] & self.light_level['dark'] & self.time_of_day['morning'], 
                         self.brightness['high'])
        
        self.rules = [rule1, rule2, rule3, rule4, rule5, rule6, rule7, rule8]
    
    def control(self, light_level, time_of_day, motion_detected):
        """
        Compute brightness control
        
        Args:
            light_level (float): Ambient light level (0-1000 lux)
            time_of_day (float): Hour of the day (0-23)
            motion_detected (float): 0 or 1
        
        Returns:
            float: Desired brightness level (0-100)
        """
        self.simulator.input['light_level'] = light_level
        self.simulator.input['time_of_day'] = time_of_day
        self.simulator.input['motion_detected'] = motion_detected
        
        try:
            self.simulator.compute()
            return self.simulator.output['brightness']
        except Exception as e:
            print(f"Error in lighting control: {e}")
            return 0
            