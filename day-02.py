# Day 2: moles
# Ask for a mass in grams and an Mr, both whole numbers.
# Print the number of moles.
# Example: 36, 18 -> 2.0

# My steps in plain English:
# 1. Ask for the mass in grams and turn it into a whole number.
# 2. Ask for the Mr and turn it into a whole number.
# 3. Divide the mass by the Mr to get the moles.
# 4. Print the moles.

print('Please Enter the Mass of your substance in grams as a whole number')
mass = int(input('Mass: '))
print('Please Enter the Mr of your substance as a whole number')
mr = int(input('Mr: '))
# i wasn't sure how to divide in python so i ran a smaller script to test it out
mol = mass / mr 
print('The moles in the substance are',mol)
