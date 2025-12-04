distance_meters = 490
time_minutes = 7
time_seconds = time_minutes * 60  # Convert minutes to seconds

# Calculate Speed: Speed = Distance / Time
speed_mps = distance_meters / time_seconds

# Print the answer without any decimal point (using integer conversion)
result_3 = int(speed_mps)
print(f"Speed in meters per second (m/s, integer): {result_3}")
