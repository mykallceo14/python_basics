name = input("Enter your name: ")
birth_year = int(input("Enter your birth year: "))
current_year = int(input("Enter your current year: "))
age = birth_year - current_year
print("Your current age is", age)
height = int(input("Enter your height: "))
weight = int(input("Enter your weight: "))
height_in_meters = height/100
bmi = weight / (height_in_meters*height_in_meters)
print(bmi)
if bmi < 18.5:
    print("You are underweight")
elif bmi < 25:
    print("You are normal")
elif bmi < 30:
    print("You are obese")
else:
    print("You are extremely overweight")

