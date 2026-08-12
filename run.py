#!/usr/bin/env python
"""
Run the Smart Home Automation System
"""

import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Add src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src'))

# Now import from src.main
try:
    from src.main import main
except ImportError:
    # If the above fails, try direct import
    from main import main

if __name__ == "__main__":
    main()
    