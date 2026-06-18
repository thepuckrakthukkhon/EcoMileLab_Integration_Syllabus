# Python utility to compute SHA-256 for firmware verification
import hashlib
import sys

def get_sha256(filepath):
    sha256_hash = hashlib.sha256()
    with open(filepath, "rb") as f:
        # Read in chunks of 4KB
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

if __name__ == "__main__":
    # Test on a dummy file
    with open("firmware_v1.0.bin", "w") as f:
        f.write("EcoMileLab Firmware Binary Dummy Content")
    print("Firmware Checksum (SHA-256):", get_sha256("firmware_v1.0.bin"))
