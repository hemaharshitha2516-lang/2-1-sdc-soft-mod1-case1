import time

class Actuator:
    """Base class for actuators"""
    
    def __init__(self, name):
        self.name = name
        self.status = False
        self.value = 0
    
    def activate(self):
        self.status = True
        return f"{self.name} activated"
    
    def deactivate(self):
        self.status = False
        self.value = 0
        return f"{self.name} deactivated"
    
    def set_value(self, value):
        self.value = value
        if value > 0:
            self.status = True
        else:
            self.status = False
        return f"{self.name} set to {value}%"


class Thermostat(Actuator):
    """Thermostat for temperature control"""
    
    def __init__(self):
        super().__init__("Thermostat")
        self.temperature = 22.0
        self.target_temperature = 22.0
    
    def set_heating(self, heating_level):
        """Set heating level (0-100)"""
        self.set_value(heating_level)
        # Simulate temperature change
        if heating_level > 0:
            self.temperature += 0.1 * (heating_level / 100)
        return self.set_value(heating_level)
    
    def set_cooling(self, cooling_level):
        """Set cooling level (0-100)"""
        self.set_value(cooling_level)
        # Simulate temperature change
        if cooling_level > 0:
            self.temperature -= 0.1 * (cooling_level / 100)
        return self.set_value(cooling_level)
    
    def get_status(self):
        return {
            'name': self.name,
            'status': self.status,
            'temperature': self.temperature,
            'heating': self.value if self.status else 0
        }


class Fan(Actuator):
    """Fan for air circulation"""
    
    def __init__(self):
        super().__init__("Fan")
        self.speed = 0
    
    def set_speed(self, speed):
        """Set fan speed (0-100)"""
        self.speed = speed
        return self.set_value(speed)
    
    def get_status(self):
        return {
            'name': self.name,
            'status': self.status,
            'speed': self.speed
        }


class Light(Actuator):
    """Smart Light"""
    
    def __init__(self):
        super().__init__("Light")
        self.brightness = 0
        self.color = "white"
    
    def set_brightness(self, brightness):
        """Set brightness (0-100)"""
        self.brightness = brightness
        return self.set_value(brightness)
    
    def set_color(self, color):
        """Set light color"""
        self.color = color
        return f"Color set to {color}"
    
    def get_status(self):
        return {
            'name': self.name,
            'status': self.status,
            'brightness': self.brightness,
            'color': self.color
        }


class HVACSystem:
    """Complete HVAC system combining heating, cooling, and fan"""
    
    def __init__(self):
        self.heater = Thermostat()
        self.cooler = Thermostat()
        self.fan = Fan()
    
    def apply_control(self, heating, cooling, fan_speed):
        """Apply control outputs to HVAC system"""
        results = []
        
        # Apply heating and cooling (mutually exclusive)
        if heating > cooling:
            results.append(self.heater.set_heating(heating))
            self.cooler.set_cooling(0)
        else:
            results.append(self.cooler.set_cooling(cooling))
            self.heater.set_heating(0)
        
        results.append(self.fan.set_speed(fan_speed))
        
        return results
    
    def get_status(self):
        """Get current HVAC status"""
        return {
            'heater': self.heater.get_status(),
            'cooler': self.cooler.get_status(),
            'fan': self.fan.get_status()
        }