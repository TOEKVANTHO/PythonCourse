# Problem 1:
# Write a program to: 
# Ask the user for their name and age. 
# Print: Hello [name], you are [age] years old.
# Problem 2: Write a program that asks the user for two numbers and prints the larger one.
# Problem 3: Write a program that asks for three numbers and prints their average.
# ______________________________________________
# STEP 1 ( READING THE PROBLEMS)
# Create a new Python file and name it.
# Create variables for name and age.
# Use the input() function to get user input for name and age.
#print HELLO [name], you are [age] years old.
# STEP 2 (PLANNING THE SOLUTION)
# Store vaiables for the two numbers.
# use soultion to compare the two numbers.
# Print the larger number.
# STEP 3 (CODING THE SOLUTION)
# ask the user for three numbers.
# Calculate the average of the three numbers.
# Print the average.
# -------------------SOLUTION------------------
print("Hello,sir/madam")
name=input("What is your name?: ")
age=int(input("How old are you?: "))
print("Hello",name,",you are",age,"years old.")
# PROBLEM 2
num1=int(input("Enter first number: "))
num2=int(input("Enter second number: "))
if num1>num2:
    print("The larger number is:",num1)
elif num2>num1:
    print("The larger number is:",num2)
else:
    print("Both numbers are equal.")    
# PROBLEM 3
num1=int(input("Enter first number: "))
num2=int(input("Enter second number: "))
num3=int(input("Enter third number: "))
average=(num1+num2+num3)/3
print("The average of the three numbers is:",average)
# Done------------------------------