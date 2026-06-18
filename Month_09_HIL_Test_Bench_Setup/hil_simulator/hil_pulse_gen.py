# Python script to run on a secondary ESP32/microcontroller acting as HIL simulator
# Simulates throttle analog outputs and wheel speed pulse generation
import time

def simulate_hil():
    print("--- Starting EcoMileLab HIL Simulator ---")
    
    # Target simulated metrics
    simulated_speed_kmh = 0.0
    simulated_throttle_percent = 0
    
    while True:
        # Simulate acceleration ramp
        if simulated_throttle_percent < 80:
            simulated_throttle_percent += 5
            simulated_speed_kmh += 1.5
        else:
            simulated_throttle_percent = 80
            simulated_speed_kmh += 0.2
            
        if simulated_speed_kmh > 45.0:
            simulated_speed_kmh = 45.0
            
        # 1. Simulate Dual Throttle (ADC Outputs)
        # Channel A: 0.5V to 2.5V (corresponding to 0-100%)
        # Channel B: 1.0V to 3.0V (dual safety offset)
        v_a = 0.5 + (simulated_throttle_percent / 100.0) * 2.0
        v_b = 1.0 + (simulated_throttle_percent / 100.0) * 2.0
        
        # 2. Simulate wheel speed pulses (Hall Sensor frequency)
        # Wheel circumference = ~1.5 meters. 1 pulse per revolution.
        # Speed (m/s) = speed_kmh / 3.6
        # Speed (rps) = Speed (m/s) / 1.5
        # Frequency (Hz) = Speed (rps)
        speed_ms = simulated_speed_kmh / 3.6
        rps = speed_ms / 1.5
        pulse_interval_sec = 1.0 / rps if rps > 0 else 999.0
        
        print(f"[HIL Out] Speed: {simulated_speed_kmh:.2f} km/h (Pulse: {rps:.2f} Hz) | "
              f"Throttle: {simulated_throttle_percent}% (ChA: {v_a:.2f}V, ChB: {v_b:.2f}V)")
              
        time.sleep(0.5)

if __name__ == "__main__":
    simulate_hil()
