# Calculation script to trigger coasting indicators
# Inputs: Target speed, current speed, distance to next corner
def advise_driver(current_speed_kmh, distance_meters, target_corner_speed_kmh=15.0):
    # Deceleration rate assumed under coasting (no brakes, no throttle)
    decel_rate_mss = 0.15 # 0.15 m/s^2 deceleration
    
    u = current_speed_kmh / 3.6
    v = target_corner_speed_kmh / 3.6
    
    # Required distance to decelerate safely from u to v
    # v^2 = u^2 + 2as -> s = (v^2 - u^2) / (2a)
    # Since it's deceleration, a = -decel_rate_mss
    required_dist = (v**2 - u**2) / (2 * -decel_rate_mss)
    
    if distance_meters <= required_dist:
        return "⚠️ COAST NOW (RELEASE THROTTLE) ⚠️"
    return "🚀 MAINTAIN SPEED"

if __name__ == "__main__":
    print("Corner in 80m, speed 30km/h:", advise_driver(30.0, 80))
    print("Corner in 30m, speed 30km/h:", advise_driver(30.0, 30))
