import os
bin_file = "Debug/Blink_Led.bin"
app_size_bytes = os.path.getsize(bin_file)
print(f"Application size: {app_size_bytes} bytes")
