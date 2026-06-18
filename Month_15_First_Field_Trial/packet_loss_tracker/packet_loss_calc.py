# Script to evaluate LoRa transceiver health during the first drive test
def calculate_packet_loss(received_seqs):
    if not received_seqs:
        return 100.0
        
    expected_count = max(received_seqs) - min(received_seqs) + 1
    actual_count = len(set(received_seqs))
    lost_count = expected_count - actual_count
    
    loss_rate = (lost_count / expected_count) * 100.0
    return loss_rate, expected_count, lost_count

if __name__ == "__main__":
    # Test sequence representing sequence IDs received in pit telemetry
    received = [1, 2, 3, 5, 6, 8, 9, 10]
    rate, expected, lost = calculate_packet_loss(received)
    print(f"Expected: {expected} packets, Lost: {lost} packets")
    print(f"Packet Loss Rate: {rate:.2f}%")
