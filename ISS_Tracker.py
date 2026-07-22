import requests
import math
import time
import os

ISSresponse = requests.get("http://api.open-notify.org/iss-now.json")
latitude = ISSresponse.json()["iss_position"]["latitude"]
longitude = ISSresponse.json()["iss_position"]["longitude"]
last_time = time.perf_counter()  # timestamp of that first request
first_latitude = latitude
first_longitude = longitude

mean = 0
mean_count = 0

def haversine(lat1, lon1, lat2, lon2):
    R = 6371.0  # Earth radius in kilometers

    lat1_rad = math.radians(float(lat1))
    lon1_rad = math.radians(float(lon1))
    lat2_rad = math.radians(float(lat2))
    lon2_rad = math.radians(float(lon2))

    dlat = lat2_rad - lat1_rad
    dlon = lon2_rad - lon1_rad

    a = math.sin(dlat / 2)**2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    distance = R * c
    return distance

while True:
    last_latitude = latitude
    last_longitude = longitude

    try:
        ISSresponse = requests.get("http://api.open-notify.org/iss-now.json")
        ISSresponse.raise_for_status()
        latitude = ISSresponse.json()["iss_position"]["latitude"]
        longitude = ISSresponse.json()["iss_position"]["longitude"]
    except requests.RequestException as e:
        print(f"Error fetching ISS data: {e}")
        continue  # skip this iteration if the request failed

    current_time = time.perf_counter()
    t = current_time - last_time
    last_time = current_time  # update for the next loop

    distance = haversine(last_latitude, last_longitude, latitude, longitude)
    velocity = distance / t  # in km/s

    os.system('cls' if os.name == 'nt' else 'clear')
    
    mean += velocity
    mean_count += 1
    if mean_count == 1:
        first_latitude = latitude
        first_longitude = longitude
    start_distance = haversine(first_latitude, first_longitude, latitude, longitude)

    print(f"Latitude: {latitude}, Longitude: {longitude}")
    print(f"Distance traveled since started tracking: {start_distance:.4f} km \n")
    print(f"Velocity: {velocity:.4f} km/s. Approx {velocity * 3600:.2f} km/h")
    print(f"Average velocity: {mean / mean_count:.4f} km/s")

    time.sleep(1)  # optional: avoid hammering the API too fast