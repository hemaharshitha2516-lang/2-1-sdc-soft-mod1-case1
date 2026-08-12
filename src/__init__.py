"""
Smart Home Automation System
A fuzzy logic-based intelligent home automation system
"""

__version__ = "1.0.0"
__author__ = "Your Name"

# Import main components for easier access
from .fuzzy_controller import FuzzyClimateController, SmartLightingController
from .sensors import SensorSimulator
from .actuators import HVACSystem, Light
from .utils import DataLogger
