import random

# Number of rolls
rolls = 20  

count_6 = 0
count_1 = 0
double_6 = 0

previous_roll = 0

for i in range(rolls):
    roll = random.randint(1, 6)

    # Count 6s and 1s
    if roll == 6:
        count_6 += 1
    if roll == 1:
        count_1 += 1

    # Count two 6s in a row
    if roll == 6 and previous_roll == 6:
        double_6 += 1

    previous_roll = roll

    print(f"Roll {i+1}: {roll}")

# Print summary
print("\nSUMMARY:")
print("Total rolls:", rolls)
print("Number of times rolled 6:", count_6)
print("Number of times rolled 1:", count_1)
print("Number of times two 6s occurred in a row:", double_6)
