import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

def generate_smart_home_dataset(n_samples=50):
    """
    Generate a synthetic dataset for smart home automation
    
    Args:
        n_samples (int): Number of samples to generate
    
    Returns:
        pd.DataFrame: Generated dataset
    """
    
    # Set seed for reproducibility
    np.random.seed(42)
    random.seed(42)
    
    # Initialize data structures
    data = {
        'timestamp': [],
        'temperature': [],
        'humidity': [],
        'occupancy': [],
        'light_level': [],
        'time_of_day': [],
        'motion_detected': [],
        'heating': [],
        'cooling': [],
        'fan_speed': [],
        'brightness': [],
        'season': [],
        'day_of_week': [],
        'is_weekend': []
    }
    
    # Start time (simulate a week of data)
    start_time = datetime(2026, 8, 1, 0, 0, 0)  # August 1, 2026
    
    # Generate data
    for i in range(n_samples):
        # Current timestamp (5-minute intervals)
        current_time = start_time + timedelta(minutes=5 * i)
        
        # Time features
        hour = current_time.hour
        minute = current_time.minute
        time_of_day = hour + minute / 60.0
        day_of_week = current_time.weekday()
        is_weekend = 1 if day_of_week >= 5 else 0
        
        # Season (summer for August)
        season = 'summer'
        
        # Temperature simulation with daily cycle and randomness
        # Base temperature varies by season
        base_temp = 22.0
        
        # Daily temperature cycle (peak at 2 PM, minimum at 5 AM)
        daily_cycle = 8 * np.sin((hour - 6) * np.pi / 12)
        
        # Random variation
        random_temp = np.random.normal(0, 1.5)
        
        # Weekend effect (slightly warmer due to more activity)
        weekend_effect = 2.0 if is_weekend else 0
        
        temperature = base_temp + daily_cycle + random_temp + weekend_effect
        temperature = max(10, min(40, temperature))
        
        # Humidity simulation (inverse relationship with temperature)
        base_humidity = 50.0
        humidity_cycle = -15 * np.sin((hour - 6) * np.pi / 12)
        random_humidity = np.random.normal(0, 5)
        
        # Higher humidity when temperature is lower
        humidity = base_humidity + humidity_cycle + random_humidity
        humidity = max(20, min(90, humidity))
        
        # Occupancy simulation based on time and day
        if is_weekend:
            # Weekend occupancy pattern
            if 8 <= hour <= 10:
                occupancy = random.randint(1, 3)
            elif 11 <= hour <= 14:
                occupancy = random.randint(2, 5)
            elif 15 <= hour <= 18:
                occupancy = random.randint(1, 4)
            elif 19 <= hour <= 23:
                occupancy = random.randint(2, 4)
            elif 0 <= hour <= 7:
                occupancy = random.randint(0, 2)
            else:
                occupancy = random.randint(0, 2)
        else:
            # Weekday occupancy pattern
            if 6 <= hour <= 8:
                occupancy = random.randint(1, 3)
            elif 9 <= hour <= 11:
                occupancy = random.randint(0, 2)
            elif 12 <= hour <= 13:
                occupancy = random.randint(2, 4)
            elif 14 <= hour <= 17:
                occupancy = random.randint(0, 2)
            elif 18 <= hour <= 22:
                occupancy = random.randint(2, 5)
            elif 23 <= hour or hour <= 5:
                occupancy = random.randint(0, 1)
            else:
                occupancy = random.randint(0, 2)
        
        # Light level simulation (based on time and weather)
        # Daylight cycle
        if 6 <= hour <= 18:
            daylight = 1000 * np.sin((hour - 6) * np.pi / 12)
        else:
            daylight = 0
        
        # Cloud cover effect (0.3 to 1.0)
        cloud_cover = random.uniform(0.4, 1.0)
        light_level = daylight * cloud_cover
        
        # Artificial lighting if dark and occupied
        if daylight < 100 and occupancy > 0:
            light_level = random.uniform(50, 200)
        
        light_level = max(0, min(1000, light_level))
        
        # Motion detection based on occupancy
        if occupancy > 0 and (8 <= hour <= 22):
            motion_detected = 1 if random.random() < 0.7 else 0
        else:
            motion_detected = 0
        
        # Fuzzy Logic Control Outputs
        # These are simulated outputs from the fuzzy controller
        
        # Temperature control
        if temperature < 18:
            heating = min(100, (18 - temperature) * 15 + random.uniform(0, 10))
            cooling = 0
        elif temperature > 26:
            heating = 0
            cooling = min(100, (temperature - 26) * 15 + random.uniform(0, 10))
        else:
            heating = 0
            cooling = 0
        
        # Adjust for occupancy
        if occupancy >= 4:
            if temperature > 24:
                cooling = min(100, cooling + 20)
            if temperature < 20:
                heating = min(100, heating + 20)
        
        # Fan speed based on temperature and humidity
        if humidity > 70 or temperature > 28:
            fan_speed = min(100, (humidity - 50) * 2 + (temperature - 20) * 5 + random.uniform(0, 10))
        elif temperature > 24 or humidity > 60:
            fan_speed = min(100, (temperature - 20) * 10 + (humidity - 40) * 2 + random.uniform(0, 10))
        else:
            fan_speed = max(0, random.uniform(0, 20))
        
        # Ensure fan is on if cooling is active
        if cooling > 0:
            fan_speed = max(fan_speed, 30)
        
        # Lighting control based on light level, time, and motion
        if motion_detected == 0:
            brightness = 0
        elif light_level < 50:
            brightness = 90 + random.uniform(0, 10)
        elif light_level < 200:
            brightness = 60 + random.uniform(0, 20)
        elif light_level < 500:
            brightness = 30 + random.uniform(0, 20)
        else:
            brightness = random.uniform(0, 10)
        
        # Adjust lighting for time of day
        if 22 <= hour or hour <= 6:
            brightness = min(100, brightness * 0.5)
        
        # Store data
        data['timestamp'].append(current_time)
        data['temperature'].append(round(temperature, 2))
        data['humidity'].append(round(humidity, 2))
        data['occupancy'].append(occupancy)
        data['light_level'].append(round(light_level, 2))
        data['time_of_day'].append(round(time_of_day, 2))
        data['motion_detected'].append(motion_detected)
        data['heating'].append(round(heating, 2))
        data['cooling'].append(round(cooling, 2))
        data['fan_speed'].append(round(fan_speed, 2))
        data['brightness'].append(round(brightness, 2))
        data['season'].append(season)
        data['day_of_week'].append(day_of_week)
        data['is_weekend'].append(is_weekend)
    
    # Create DataFrame
    df = pd.DataFrame(data)
    
    return df

def save_dataset(df, filename='sensor_data.csv'):
    """
    Save the dataset to a CSV file
    
    Args:
        df (pd.DataFrame): DataFrame to save
        filename (str): Output filename
    """
    # Create data directory if it doesn't exist
    os.makedirs(os.path.dirname(filename) if os.path.dirname(filename) else '.', exist_ok=True)
    
    # Save to CSV
    df.to_csv(filename, index=False)
    print(f"✅ Dataset saved to {filename}")
    print(f"📊 Total samples: {len(df)}")
    print(f"📈 Columns: {list(df.columns)}")

def display_statistics(df):
    """
    Display statistical summary of the dataset
    
    Args:
        df (pd.DataFrame): DataFrame to analyze
    """
    print("\n" + "=" * 50)
    print("📊 DATASET STATISTICS")
    print("=" * 50)
    
    # Numeric columns
    numeric_cols = ['temperature', 'humidity', 'occupancy', 'light_level', 
                   'time_of_day', 'heating', 'cooling', 'fan_speed', 'brightness']
    
    print("\n📈 Numerical Features:")
    for col in numeric_cols:
        if col in df.columns:
            print(f"\n{col}:")
            print(f"  Mean: {df[col].mean():.2f}")
            print(f"  Std: {df[col].std():.2f}")
            print(f"  Min: {df[col].min():.2f}")
            print(f"  Max: {df[col].max():.2f}")
    
    # Categorical features
    print("\n📊 Categorical Features:")
    if 'season' in df.columns:
        print(f"\nSeason Distribution:")
        print(df['season'].value_counts())
    
    if 'is_weekend' in df.columns:
        print(f"\nWeekend Distribution:")
        print(df['is_weekend'].value_counts())
    
    # Correlation matrix for key variables
    print("\n🔄 Correlation Matrix (Selected Features):")
    selected_cols = ['temperature', 'humidity', 'occupancy', 'light_level', 
                    'heating', 'cooling', 'fan_speed', 'brightness']
    correlation = df[selected_cols].corr()
    print(correlation.round(2))

def visualize_dataset(df):
    """
    Create visualizations of the dataset
    
    Args:
        df (pd.DataFrame): DataFrame to visualize
    """
    import matplotlib.pyplot as plt
    
    fig, axes = plt.subplots(3, 2, figsize=(15, 12))
    
    # Temperature over time
    axes[0, 0].plot(df['timestamp'], df['temperature'], 'r-', linewidth=1)
    axes[0, 0].set_title('Temperature Over Time')
    axes[0, 0].set_ylabel('Temperature (°C)')
    axes[0, 0].grid(True)
    axes[0, 0].tick_params(axis='x', rotation=45)
    
    # Humidity over time
    axes[0, 1].plot(df['timestamp'], df['humidity'], 'b-', linewidth=1)
    axes[0, 1].set_title('Humidity Over Time')
    axes[0, 1].set_ylabel('Humidity (%)')
    axes[0, 1].grid(True)
    axes[0, 1].tick_params(axis='x', rotation=45)
    
    # Occupancy over time
    axes[1, 0].plot(df['timestamp'], df['occupancy'], 'g-', linewidth=1)
    axes[1, 0].set_title('Occupancy Over Time')
    axes[1, 0].set_ylabel('Number of People')
    axes[1, 0].grid(True)
    axes[1, 0].tick_params(axis='x', rotation=45)
    
    # HVAC Controls
    axes[1, 1].plot(df['timestamp'], df['heating'], 'r-', label='Heating', linewidth=1)
    axes[1, 1].plot(df['timestamp'], df['cooling'], 'b-', label='Cooling', linewidth=1)
    axes[1, 1].plot(df['timestamp'], df['fan_speed'], 'g-', label='Fan Speed', linewidth=1)
    axes[1, 1].set_title('HVAC Control Outputs')
    axes[1, 1].set_ylabel('Control Level (%)')
    axes[1, 1].legend()
    axes[1, 1].grid(True)
    axes[1, 1].tick_params(axis='x', rotation=45)
    
    # Lighting
    axes[2, 0].plot(df['timestamp'], df['light_level'], 'y-', label='Ambient Light', linewidth=1)
    axes[2, 0].set_title('Lighting Conditions')
    axes[2, 0].set_ylabel('Light Level (lux)')
    axes[2, 0].legend()
    axes[2, 0].grid(True)
    axes[2, 0].tick_params(axis='x', rotation=45)
    
    # Brightness
    axes[2, 1].plot(df['timestamp'], df['brightness'], 'm-', label='Brightness Control', linewidth=1)
    axes[2, 1].set_title('Lighting Control')
    axes[2, 1].set_ylabel('Brightness (%)')
    axes[2, 1].legend()
    axes[2, 1].grid(True)
    axes[2, 1].tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    plt.show()

def main():
    """
    Main function to generate and analyze the dataset
    """
    print("=" * 50)
    print("🏠 SMART HOME DATASET GENERATOR")
    print("=" * 50)
    
    # Generate dataset with 50 samples
    print("\n🔧 Generating dataset with 50 samples...")
    df = generate_smart_home_dataset(n_samples=50)
    
    # Save dataset
    save_dataset(df, 'smart_home_data_50_samples.csv')
    
    # Display statistics
    display_statistics(df)
    
    # Display first few rows
    print("\n" + "=" * 50)
    print("📋 SAMPLE DATA (First 5 rows)")
    print("=" * 50)
    print(df.head())
    
    # Display last few rows
    print("\n📋 SAMPLE DATA (Last 5 rows)")
    print("=" * 50)
    print(df.tail())
    
    # Show data types and missing values
    print("\n" + "=" * 50)
    print("💾 DATA INFO")
    print("=" * 50)
    print(df.info())
    
    # Visualize dataset
    try:
        visualize_dataset(df)
    except Exception as e:
        print(f"\n⚠️  Visualization error: {e}")
        print("   (Matplotlib may not be available)")
    
    # Additional analysis
    print("\n" + "=" * 50)
    print("📊 ADDITIONAL INSIGHTS")
    print("=" * 50)
    
    # Average values by time of day
    print("\nAverage Temperature by Hour:")
    df['hour'] = df['timestamp'].dt.hour
    hourly_avg = df.groupby('hour')['temperature'].mean()
    for hour, temp in hourly_avg.items():
        print(f"  {hour:02d}:00 - {temp:.2f}°C")
    
    # Occupancy patterns
    print("\nOccupancy Patterns:")
    print(f"  Peak Occupancy: {df['occupancy'].max()} people")
    print(f"  Average Occupancy: {df['occupancy'].mean():.2f} people")
    print(f"  Empty Rooms: {(df['occupancy'] == 0).sum()} samples ({((df['occupancy'] == 0).sum() / len(df)) * 100:.1f}%)")
    
    # Energy usage patterns
    avg_heating = df['heating'].mean()
    avg_cooling = df['cooling'].mean()
    avg_fan = df['fan_speed'].mean()
    print(f"\nAverage Energy Usage:")
    print(f"  Heating: {avg_heating:.2f}%")
    print(f"  Cooling: {avg_cooling:.2f}%")
    print(f"  Fan: {avg_fan:.2f}%")
    print(f"  Total HVAC: {avg_heating + avg_cooling:.2f}%")
    
    print("\n" + "=" * 50)
    print("✅ Dataset generation complete!")
    print("=" * 50)

if __name__ == "__main__":
    main()