#
# Reflection:

# 1. Share what you liked about this assignment:

# I liked learning how to create a paint job estimator because it showed me how Python can be used to solve real-world problems. I also liked seeing how the program calculates the total cost of a painting job.

# 2. Share what you struggled with:

# I struggled with understanding how to connect the different functions and make sure the calculations were correct. I also had to pay attention to entering the correct information and validating user input.

# 3. Explain in your own words what a function is and how to code and use one:

# A function is a section of code that performs a specific task. You create a function using the def keyword give it a name, and put the instructions inside it. You use a function by calling its name when you need that task performed.

# 4. In your own words share 2 reasons why you should code functions:

#1. Functions help organize code and make programs easier to read and understand.

#2. Functions allow you to reuse code instead of writing the same instructions over and over again.

import math


def getFloatInput(promptCEC):
    while True:
        try:
            valueCEC = float(input(promptCEC))

            if valueCEC <= 0:
                print("Error: Enter a value greater than zero.")
            else:
                return valueCEC

        except ValueError:
            print("Error: Enter a numeric value.")


def getGallonsOfPaint(wallSpaceCEC, feetPerGallonCEC):
    gallonsCEC = math.ceil(wallSpaceCEC / feetPerGallonCEC)
    return gallonsCEC


def getLaborHours(hoursPerGallonCEC, totalGallonsCEC):
    laborHoursCEC = hoursPerGallonCEC * totalGallonsCEC
    return laborHoursCEC


def getLaborCost(laborHoursCEC, laborChargeCEC):
    laborCostCEC = laborHoursCEC * laborChargeCEC
    return laborCostCEC


def getPaintCost(totalGallonsCEC, paintPriceCEC):
    paintCostCEC = totalGallonsCEC * paintPriceCEC
    return paintCostCEC


def getSalesTax(stateCEC):
    stateCEC = stateCEC.upper()

    if stateCEC == "CT":
        taxRateCEC = 0.06
    elif stateCEC == "MA":
        taxRateCEC = 0.0625
    elif stateCEC == "ME":
        taxRateCEC = 0.085
    elif stateCEC == "NH":
        taxRateCEC = 0.0
    elif stateCEC == "RI":
        taxRateCEC = 0.07
    elif stateCEC == "VT":
        taxRateCEC = 0.06
    else:
        taxRateCEC = 0.0

    return taxRateCEC


def showCostEstimate(lastNameCEC, totalGallonsCEC, laborHoursCEC,
                     paintCostCEC, laborCostCEC, taxRateCEC):

    subtotalCEC = paintCostCEC + laborCostCEC
    taxCEC = subtotalCEC * taxRateCEC
    totalCostCEC = subtotalCEC + taxCEC

    print()
    print("Gallons of paint: ", totalGallonsCEC)
    print("Hours of labor: ", format(laborHoursCEC, ".1f"))
    print("Paint charges: $", format(paintCostCEC, ",.2f"), sep="")
    print("Labor charges: $", format(laborCostCEC, ",.2f"), sep="")
    print("Tax: $", format(taxCEC, ",.2f"), sep="")
    print("Total cost: $", format(totalCostCEC, ",.2f"), sep="")

    fileNameCEC = lastNameCEC + "_PaintJobOutput.txt"

    with open(fileNameCEC, "w") as outputFileCEC:
        outputFileCEC.write("Gallons of paint: " + str(totalGallonsCEC) + "\n")
        outputFileCEC.write("Hours of labor: " + format(laborHoursCEC, ".1f") + "\n")
        outputFileCEC.write("Paint charges: $" + format(paintCostCEC, ",.2f") + "\n")
        outputFileCEC.write("Labor charges: $" + format(laborCostCEC, ",.2f") + "\n")
        outputFileCEC.write("Tax: $" + format(taxCEC, ",.2f") + "\n")
        outputFileCEC.write("Total cost: $" + format(totalCostCEC, ",.2f") + "\n")

    print("File: " + fileNameCEC + " was created.")


def main():
    wallSpaceCEC = getFloatInput("Enter wall space in square feet: ")
    paintPriceCEC = getFloatInput("Enter paint price per gallon: ")
    feetPerGallonCEC = getFloatInput("Enter feet per gallon: ")
    hoursPerGallonCEC = getFloatInput("How many labor hours per gallon: ")
    laborChargeCEC = getFloatInput("Labor charge per hour: ")

    stateCEC = input("State job is in: ")
    lastNameCEC = input("Customer Last Name: ")

    totalGallonsCEC = getGallonsOfPaint(wallSpaceCEC, feetPerGallonCEC)
    laborHoursCEC = getLaborHours(hoursPerGallonCEC, totalGallonsCEC)
    laborCostCEC = getLaborCost(laborHoursCEC, laborChargeCEC)
    paintCostCEC = getPaintCost(totalGallonsCEC, paintPriceCEC)
    taxRateCEC = getSalesTax(stateCEC)

    showCostEstimate(
        lastNameCEC,
        totalGallonsCEC,
        laborHoursCEC,
        paintCostCEC,
        laborCostCEC,
        taxRateCEC
    )


main()
