total_jumping_jacks = 0

for i in range(10):    # 10 sets of 10 = 100 total
    print(f"Complete set {i+1}: Do 10 jumping jacks.")
    total_jumping_jacks += 10

    tired = input("Are you tired? (yes/no): ").lower()

    if tired == "yes" or tired == "y":
        skip = input("Do you want to skip the remaining sets? (yes/no): ").lower()
        if skip == "yes" or skip == "y":
            break

print(f"\nYou have completed a total of {total_jumping_jacks} jumping jacks.")
