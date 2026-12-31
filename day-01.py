# Daily problem 1 (2026-12-31)
# Question: Ask for 5 whole numbers, one at a time. Print their total.
# Example: 3, 5, 2, 10, 1 -> 21
# What I'm solving: read 5 numbers from the user in a loop and keep a running total
# asking for 5 inputs for 5 integers
#what are some edge cases if they have decimals its repeated 5 times

total = 0

for num in range(5):
    input_num  = int(input('Enter an integer: '))
      # int() doesn't prevent decimals: input() gives the string '2.5', int() can't convert it, so the program crashes with a ValueError
    total += input_num


print('the total of the 5 integers is:', total)  
# the total of the 5 integers is whatever i want it to be because the total += adds them together like in my Mr Calculator