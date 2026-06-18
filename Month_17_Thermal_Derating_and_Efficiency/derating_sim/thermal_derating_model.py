# Python simulation of thermal derating curve for motor protection
def calculate_derated_current(temp, base_max_current=40.0):
    # Limits
    critical_temp = 85.0
    warning_temp = 70.0
    
    if temp < warning_temp:
        return base_max_current
    elif temp >= critical_temp:
        return 0.0 # Shutdown motor
    else:
        # Linear derating from 70C (100% current) to 85C (0% current)
        factor = (critical_temp - temp) / (critical_temp - warning_temp)
        return base_max_current * factor

if __name__ == "__main__":
    temps = [65.0, 72.0, 80.0, 86.0]
    for t in temps:
        allowed = calculate_derated_current(t)
        print(f"Temp: {t}C -> Allowed Motor Current: {allowed:.2f} A")
