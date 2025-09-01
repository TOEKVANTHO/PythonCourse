age = int(input("Enter your age:"))  

if age >= 1 and age < 13:
    print("Kid")

elif age >= 14 and age < 19:
    print("Teenager")   

elif age >= 20 and age < 22:
    print("Adult")

elif age >= 22:
    print("Old Ppl")

elif age < 1:
    print("Baby")

else:
    print("invalid")   