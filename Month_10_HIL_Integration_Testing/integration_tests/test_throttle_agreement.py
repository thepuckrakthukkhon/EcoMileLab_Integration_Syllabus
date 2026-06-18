# Unit test script for dual-channel throttle discrepancy checks
import unittest

def check_throttle_agreement(val_a, val_b, threshold=0.1):
    # Normalized throttle input (0.0 to 1.0)
    # Channel A maps 0.5V-2.5V to 0.0-1.0
    # Channel B maps 1.0V-3.0V to 0.0-1.0
    norm_a = (val_a - 0.5) / 2.0
    norm_b = (val_b - 1.0) / 2.0
    
    # Clip values
    norm_a = max(0.0, min(1.0, norm_a))
    norm_b = max(0.0, min(1.0, norm_b))
    
    discrepancy = abs(norm_a - norm_b)
    if discrepancy > threshold:
        return False, discrepancy  # Out of threshold -> Trigger safe mode
    return True, (norm_a + norm_b) / 2.0

class TestThrottleIntegration(unittest.TestCase):
    def test_normal_agreement(self):
        agrees, value = check_throttle_agreement(1.5, 2.0)
        self.assertTrue(agrees)
        self.assertAlmostEqual(value, 0.5)
        
    def test_discrepancy_failsafe(self):
        agrees, disc = check_throttle_agreement(0.5, 3.0)  # Major difference
        self.assertFalse(agrees)
        print(f"Failsafe Triggered: Discrepancy of {disc:.2%}")

if __name__ == "__main__":
    unittest.main()
