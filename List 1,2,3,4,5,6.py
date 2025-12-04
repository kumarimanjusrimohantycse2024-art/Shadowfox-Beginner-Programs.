# Initial list
justice_league = ["Superman", "Batman", "Wonder Woman", "Flash", "Aquaman", "Green Lantern"]
print(f"Initial Justice League: {justice_league}")
print("-" * 50)

## 1) Calculate the number of members
num_members = len(justice_league)
print(f"1) Number of members: {num_members}")
print("-" * 50)

## 2) Batman recruited Batgirl and Nightwing
justice_league.extend(["Batgirl", "Nightwing"])
print(f"2) After recruitment: {justice_league}")
print("-" * 50)

## 3) Move Wonder Woman to the beginning (0th index)
# Find her index
ww_index = justice_league.index("Wonder Woman")
# Remove her from the current position
justice_league.pop(ww_index)
# Insert her at the beginning
justice_league.insert(0, "Wonder Woman")
print(f"3) Wonder Woman as new leader: {justice_league}")
print("-" * 50)

## 4) Separate Aquaman and Flash
# We choose "Green Lantern" to move between them.
# Find the indices of Aquaman (A) and Flash (F)
aq_index = justice_league.index("Aquaman")
fl_index = justice_league.index("Flash")

# Determine the insertion point: it must be between Aq and Fl.
# Since lists are ordered, we check which one comes first.
# The insertion point will be the index AFTER the first one.
if aq_index < fl_index:
    insert_index = aq_index + 1
else:
    insert_index = fl_index + 1

# Remove Green Lantern
gl_index = justice_league.index("Green Lantern")
justice_league.pop(gl_index)

# Insert Green Lantern at the calculated index
justice_league.insert(insert_index, "Green Lantern")

print(f"4) After separating Aquaman and Flash: {justice_league}")
print("-" * 50)

## 5) Replace the existing list with a new team
new_members = ["Cyborg", "Shazam", "Hawkgirl", "Martian Manhunter", "Green Arrow"]
justice_league = new_members
print(f"5) New Justice League assembled: {justice_league}")
print("-" * 50)

## 6) Sort the Justice League alphabetically
justice_league.sort()
print(f"6) Justice League sorted alphabetically: {justice_league}")
print("-" * 50)

# BONUS: Predict the new leader (hero at the 0th index)
new_leader = justice_league[0]
print(f"BONUS: The new leader will be: **{new_leader}**")
