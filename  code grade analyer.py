#Name:Carlos E. Cortinhas Jr 
namecec=input("Name of person that we are calculating the grades for:")

Test1cec= int(input("test 1:"))

Test2cec= int(input("test 2:"))

Test3cec= int(input("test 3:"))

Test4cec= int(input("test 4:"))

while True:
    droplowestcec= input("Do you wish to drop the lowest grade? (Y OR N)")

    if droplowestcec in ("Y","N"):
        break
    else:
        print("Invalid entry please enter Y or N")


if Test1cec <= Test2cec and Test1cec <= Test3cec and Test1cec <= Test4cec:
  Averagecec = (Test2cec + Test3cec + Test4cec ) /3

elif Test2cec <= Test1cec and Test2cec <= Test3cec and Test2cec <= Test4cec:
    Averagecec = (Test1cec + Test3cec + Test4cec) /3

elif Test3cec <= Test1cec and Test3cec <= Test2cec and Test3cec <= Test4cec:
    Averagecec = (Test1cec + Test2cec + Test4cec) /3

elif Test4cec <= Test1cec and Test4cec <= Test2cec and Test4cec <= Test3cec:
    Averagecec = (Test1cec + Test2cec + Test3cec) /3
else:
    Averagecec=(Test1cec + Test2cec + Test3cec + Test4cec) /4

if Averagecec >=97:
  lettergradecec= "A+"

elif Averagecec>=94:
    lettergradecec= "A"

elif Averagecec>=90:
    lettergradecec= "A-"

elif Averagecec>=87:
    lettergradecec= "B+"

elif Averagecec>=84:
    lettergradecec= "B"

elif Averagecec>=80:
     lettergradecec= "B-"

elif Averagecec>=77:
    lettergradecec= "C+"

elif Averagecec>=74:
    lettergradecec= "C"

elif Averagecec>=70:
    lettergradecec= "C-"

elif Averagecec>=67:
    lettergradecec= "D+"

elif Averagecec>=64:
    lettergradecec= "D"

elif Averagecec>=60:
    lettergradecec= "D-"

else:
    lettergradecec= "F"


print(f"{namecec}'s test average is {Averagecec:.1f}")
print(F"Letter grade for the test's is {lettergradecec}")



# Reflection

# Share what you liked about this assignment?
# I liked learning how to calculate grades and use different statements in Python

# Share what you struggled with?
# I struggled with figuring out how to drop the lowest grade and getting the code to work correctly

# Share how you figured out how to drop the lowest grade? How many statements?
# I figured it out by comparing all four test grades using if and elif statements
# I used 4 if/elif conditions and an else statement to calculate the average without the lowest grade

# Share 3 things you learned on this assignment:

#1) How to implement ValueError to display a message when someone enters the wrong type of information

#2) How to use while True, break, and if/else statements to validate user input

#3) How to use if and elif statements to compare grades and calculate an average while dropping the lowest grade


