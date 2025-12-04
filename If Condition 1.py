# Program to determine BMI category

# Taking user input
height = float(input("Enter height in meters: "))
weight = float(input("Enter weight in kilograms: "))

# Calculating BMI
bmi = weight / (height ** 2)

# Display calculated BMI (optional)
print("Your BMI is:", round(bmi, 2))

# Determining BMI category
if bmi >= 30:
    print("Obesity")
elif bmi >= 25:
    print("Overweight")
elif bmi >= 18.5:
    print("Normal")
else:
    print("Underweight")
