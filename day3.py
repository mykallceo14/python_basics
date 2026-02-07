#comparisons (yes or no checks)
#if, else, elif
#indentation
#real decision-making programs

#comparisons

print (10>5)
print (10<5)
print (10==10)

#if statement

age = int(input("Enter your age: "))
if age >= 18:
    print ("you are old enough to reach the university")

#if+else statements
age = int(input("Enter your age: "))
if age >= 18:
    print ("you are old enough to reach the university")
else:
    print ("you are old enough to reach the university")

#elif statements (more choices)
marks = int(input("Enter your marks: "))
if marks >= 80:
    print ("Grade: A")
elif marks >= 60:
      print ("Grade: B")
elif marks >= 40:
    print ("Grade: C")
else:
    print ("Grade: Fail")

#real life solution to calculate the BMI of a person and display the results and meaning

name = input("Enter your name: ")
birth_year = int(input("Enter your birth year: "))
current_year = int(input("Enter your current year: "))
weight = float(input("Enter your weight: "))
height = float(input("Enter your height: "))
height_in_meters = height/100
BMI = weight / (height_in_meters*height_in_meters)
print(name)
print(age)
print(BMI)
if BMI < 18.5:
    print ("You are underweight")
elif BMI < 24.9:
    print ("You are normal")
elif BMI < 29.9:
    print ("You are Overweight")
else:
    print ("You are obese")


