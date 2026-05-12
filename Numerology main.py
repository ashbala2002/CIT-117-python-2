# Name: Ashbala Khan
# Assignment: Numerology
# I liked how classes helped separate the calculations from the main program, making the code cleaner.
# I struggled with organizing the calculations and making sure the helper methods worked correctly.
# The Real Estate Analyzer can be rewritten with a class to reduce repeated code and manage data and calculations more efficiently.
# 1. I learned how to create and use private helper methods like _getNameTotal to reduce repeated code for multiple calculations.
# 2. I learned how to connect two Python files by importing a class and using its methods in another file.
from Numerology import Numerology

# Get user input
sNameak = input("Enter your full name: ").strip()
sDOBak = input("Enter DOB (MM/DD/YYYY): ").strip()

# Create object
oNumerologyak = Numerology(sNameak, sDOBak)

# Display results
print("\n--- Numerology Report ---")
print("--------------------------------")

print(f"{'Client Name':15}: {oNumerologyak.getName()}")
print(f"{'Client DOB':15}: {oNumerologyak.getBirthdate()}")
print(f"{'Life Path':15}: {oNumerologyak.getLifePath()}")
print(f"{'Attitude':15}: {oNumerologyak.getAttitude()}")
print(f"{'Birthday':15}: {oNumerologyak.getBirthDay()}")
print(f"{'Personality':15}: {oNumerologyak.getPersonality()}")
print(f"{'Power Name':15}: {oNumerologyak.getPowerName()}")
print(f"{'Soul':15}: {oNumerologyak.getSoul()}")

print("--------------------------------")