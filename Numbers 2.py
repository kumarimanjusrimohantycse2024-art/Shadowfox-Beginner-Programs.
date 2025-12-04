pi = 3.14
radius = 84
water_per_sq_meter = 1.4

# Calculate Area: Area = pi * r * r
pond_area = pi * radius**2

# Calculate Total Water: Water = Pond Area * Water per square meter
total_water = pond_area * water_per_sq_meter

# Print the answer without any decimal point (using integer conversion)
result_2 = int(total_water)
print(f"Total amount of water in the pond (litres, integer): {result_2}")
