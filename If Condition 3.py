# Lists of cities per country
Australia = ["Sydney", "Melbourne", "Brisbane", "Perth"]
UAE = ["Dubai", "Abu Dhabi", "Sharjah", "Ajman"]
India = ["Mumbai", "Bangalore", "Chennai", "Delhi"]

# Function to find the country of a city
def get_country(city):
    if city in Australia:
        return "Australia"
    elif city in UAE:
        return "UAE"
    elif city in India:
        return "India"
    else:
        return None

# Taking user input
city1 = input("Enter first city: ")
city2 = input("Enter second city: ")

# Finding countries
country1 = get_country(city1)
country2 = get_country(city2)

# Checking if they belong to the same country
if country1 is None or country2 is None:
    print("One or both cities are not in the list.")
elif country1 == country2:
    print(f"Yes! {city1} and {city2} both belong to {country1}.")
else:
    print(f"No, {city1} is in {country1} and {city2} is in {country2}.")
