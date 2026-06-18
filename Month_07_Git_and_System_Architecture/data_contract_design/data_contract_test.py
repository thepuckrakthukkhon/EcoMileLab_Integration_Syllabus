# Python prototype to demonstrate Data Contract bit packaging
import struct

def pack_payload(timestamp_ms, speed_kmh, voltage_v, current_a, temp_c, failsafe_status):
    # Format: I (uint32), H (uint16), H (uint16), h (int16), b (int8), B (uint8) -> Total 12 bytes
    fmt = "<IHHhbB"
    packed = struct.pack(
        fmt,
        timestamp_ms,
        int(speed_kmh * 100),
        int(voltage_v * 100),
        int(current_a * 10),
        temp_c,
        failsafe_status
    )
    return packed

def unpack_payload(payload_bytes):
    fmt = "<IHHhbB"
    unpacked = struct.unpack(fmt, payload_bytes)
    return {
        "timestamp_ms": unpacked[0],
        "speed_kmh": unpacked[1] / 100.0,
        "voltage_v": unpacked[2] / 100.0,
        "current_a": unpacked[3] / 10.0,
        "temp_c": unpacked[4],
        "failsafe_status": bin(unpacked[5])
    }

# Quick validation
if __name__ == "__main__":
    raw = pack_payload(123456, 25.43, 48.25, -5.2, 42, 1)
    print("Packed Hex:", raw.hex())
    print("Unpacked Data:", unpack_payload(raw))
