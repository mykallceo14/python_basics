#step2 numbers#
#numbers in python#
#python understands numbers naturally#

age = 30
height = 1.75

print (age)
print (height)

#step3 math in python#
a = 10
b = 3

print(a + b) #addition#
print(a - b) #substraction#
print(a * b) #multiplication#
print(a / b) #division#

#step4 getting user input
name = input("Enter your name: ")
print ("Hello",name)

#Step5 input + Numbers (the below code will fail as input always gives TEXTS not NUMBERS )
# As a result input must be converted as shown in steps 6)
#age = input("Enter your age: ")
#print (age)
#print (age+ 12)

#step 6 Type conversion (int in this case converts text to numbers)
age = int (input("Enter your age: "))
print ("In 2 years you will be" ,age+2)

#practice for input and output#
name = input("Enter your name: ")
year_of_birth = int (input("Enter your year of birth: "))
current_year = 2026
age = current_year - year_of_birth
print ("Hello world", name)
print (age)

#my personal practice with BMI practice
weight =int(input("Enter your weight: "))
height = int(input("Enter your height: "))
height_in_meters = height/100
BMI =weight/(height_in_meters*height_in_meters)
print (BMI)



