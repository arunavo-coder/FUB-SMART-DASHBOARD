import pandas as pd
import random
from datetime import datetime, timedelta

def get_building_structure():
    """Return the building structure with floors and rooms"""
    return {
        "Ground": ["Room 101", "Room 102", "Room 103"],
        "1": ["Room 201", "Room 202", "Room 203", "Room 204"],
        "2": ["Room 301", "Room 302", "Room 303"],
        "3": ["Room 401", "Room 402", "Room 403", "Room 404"],
        "4": ["Room 501", "Room 502"],
        "5": ["Room 601", "Room 602", "Room 603"]
    }

def generate_synthetic_data():
    """Generate synthetic data for all rooms in the building"""
    building_structure = get_building_structure()
    data = {}
    
    for floor, rooms in building_structure.items():
        for room in rooms:
            room_id = room.replace(" ", "")
            power = random.randint(800, 2000)  # Random power between 800W and 2000W
            voltage = 220  # Standard voltage
            current = power / voltage
            energy_kwh = random.uniform(5, 25)  # Random energy consumption
            cost_taka = energy_kwh * 8.5  # Assuming 8.5 Taka per kWh
            carbon_emissions = energy_kwh * 500  # Assuming 500g CO2 per kWh
            
            data[room_id] = {
                'room_id': room_id,
                'room_name': room,
                'floor': floor,
                'ac_status': random.choice([True, False]),
                'power': power,
                'voltage': voltage,
                'current': round(current, 2),
                'energy_kwh': round(energy_kwh, 2),
                'cost_taka': round(cost_taka, 2),
                'carbon_emissions': round(carbon_emissions, 2)
            }
    
    return data

def generate_time_series_data(room_id, start_date, end_date):
    """Generate time series data for a specific room and date range"""
    date_range = pd.date_range(start=start_date, end=end_date, freq='H')
    
    data = []
    for timestamp in date_range:
        # Simulate different consumption patterns
        hour = timestamp.hour
        
        # Higher consumption during daytime
        if 8 <= hour <= 18:
            base_power = random.randint(1000, 2000)
        else:
            base_power = random.randint(100, 500)
        
        # Add some randomness
        power = base_power * random.uniform(0.8, 1.2)
        voltage = 220 + random.uniform(-10, 10)
        current = power / voltage
        
        data.append({
            'timestamp': timestamp,
            'power': round(power, 2),
            'voltage': round(voltage, 2),
            'current': round(current, 2)
        })
    
    return pd.DataFrame(data)