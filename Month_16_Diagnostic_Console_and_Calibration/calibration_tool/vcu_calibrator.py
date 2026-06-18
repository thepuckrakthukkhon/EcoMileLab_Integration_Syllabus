# Simple CLI script simulating a diagnostic utility over Serial
import sys

def calibrate_throttle():
    print("EcoMileLab VCU Throttle Calibrator")
    input("Keep throttle fully closed (0%) and press Enter...")
    raw_min = 1024 # Dummy ADC val
    print(f"Set MIN Calibration to: {raw_min}")
    
    input("Press throttle fully open (100%) and press Enter...")
    raw_max = 3072 # Dummy ADC val
    print(f"Set MAX Calibration to: {raw_max}")
    
    print(f"Configuration to flash: VCU_CAL_MIN={raw_min}, VCU_CAL_MAX={raw_max}")

if __name__ == "__main__":
    calibrate_throttle()
