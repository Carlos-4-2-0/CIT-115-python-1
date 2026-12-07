#Name:Carlos E,cortinhas Jr
print("Welcom to Carlos's tempeature converter")
#Assignment: Temp converter
tempcec= float(input("Enter the temperature:"))

unitcec=input("Is it fahrenheit or celsius? (c/f)")

if unitcec =="f":
    if tempcec >212:
        print("Temp can not be > 212")
    else:
        celsius = ( tempcec - 32) * 5/9
        print("Your temperature is",f"{celsius:.1f}","celsius")

elif unitcec == "c":
    fahrenheit = ( tempcec * 9/5) + 32
    print("Your temperature is", f"{fahrenheit:.1f}","Fahrenheit")

else:
    print("please enter c or f.")


#Reflection
#1)share what you liked about this assignment?
# I liked that I got to make a temperature converter. It was interesting to see how Python could convert Celsius to Fahrenheit and Fahrenheit to Celsius


#2)share what you struggled with?
# I struggled a little with remembering the formulas and making sure my `if`, `elif`, and `else` statements were written correctly. I also had to make sure I used the right variable names.


#3) explain how the if/else and if/elif/else works and how the differ.
# I used if, elif and else.
# the if checks if something is ture, and the else tells the program what to do if its false.
# the elif checks another condition if the first if is false, so the program can check more than two possibilities.


#4) share 3 things you learned on this assignment? 
#1. I learned how to use if,elif and else statements.
#2. I learned how to convert temperatures using formulas in Python.
#3. I learned how to get input from the user and use it in a program.
