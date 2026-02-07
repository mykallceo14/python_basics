#loops while & for
#What you’ll learn today
#while loop (repeat while condition is true)
#for loop (repeat for a set number of times)
#Loop control (break, continue)
#A small real program using loops

#while loop(this is when you don't know how many times a loop will repeat)

count = 1
while count <=2:
    print (count)
    count=count+1

#for (when you know the numbers of repeats)
for i in range (1,3):
    print (i)

#Loop control (break and continue)
#break control ends the loop completely when a condition is met
#loop output stops at 4 on the below because 5 is the condition needed for the loop to stop

for i in range (1,10):
    if i==5:
        break
    print(i)

#Continue control skips the loop even when the condition is met
#loop skips 4 on the below and also stops at 6 because of the range
# start stop rule where the start number is included and last number is excluded
#hence output stops at 6

for i in range (1,7):
    if i==4:
        continue
    print(i)


