# Log parser to check for heap memory leaks over 2-hour runs
import re

def analyze_heap_log(log_lines):
    heap_sizes = []
    for line in log_lines:
        match = re.search(r"Free Heap: (\d+) bytes", line)
        if match:
            heap_sizes.append(int(match.group(1)))
            
    if not heap_sizes:
        return "No heap size statements found."
        
    initial_heap = heap_sizes[0]
    final_heap = heap_sizes[-1]
    leak = initial_heap - final_heap
    
    if leak > 5000:  # Allow small fragmentation variations
        return f"🚨 Leak Detected: Lost {leak} bytes over run!"
    return f"✅ Memory Healthy: Fragmented/Lost only {leak} bytes."

if __name__ == "__main__":
    mock_log = [
        "Free Heap: 245000 bytes",
        "Free Heap: 244900 bytes",
        "Free Heap: 244500 bytes",
        "Free Heap: 244850 bytes"
    ]
    print(analyze_heap_log(mock_log))
