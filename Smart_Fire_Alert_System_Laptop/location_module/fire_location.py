# location_module/fire_location.py
import geocoder
import time

def get_location_name(retries=3, delay=2):
    """
    Returns the current location name (city, state, country) if available.
    Retries a few times if it fails.
    """
    for _ in range(retries):
        g = geocoder.ip('me')
        if g.ok and g.city:
            # Combine city, state, country
            location_name = f"{g.city}, {g.state}, {g.country}"
            print("🌍 Live Location Name:", location_name)
            return location_name
        time.sleep(delay)
    print("⚠️ Could not retrieve location name")
    return None