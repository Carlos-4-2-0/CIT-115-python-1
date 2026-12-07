
#Compound Interest with Loops
#Name:Carlos E Cortinhas Jr

print("Compound Interest Calculator")
      # Get Deposit
while True:
    try:
        fDeposit = float(input("What is the Original Deposit (positive value): "))
        if fDeposit > 0:
            break
        else:
            print("Input must be a positive numeric value")
    except ValueError:
        print("Input must be a positive numeric value")
     # Get Interest Rate     
while True:
    try:
        fInterestRate = float(input("What is the Interest Rate (positive value): "))
        if fInterestRate > 0:
            break
        else:
            print("Input must be a positive numeric value")
    except ValueError:
        print("Input must be a positive numeric value")
     # Get Number of Months
while True:
    try:
        iMonths = int(input("What is the Number of Months (positive value): "))
        if iMonths > 0:
            break
        else:
            print("Input must be a positive numeric value")
    except ValueError:
        print("Input must be a positive numeric value")

    # Get Goal Amount
while True:
    try:
        fGoal = float(input("What is the Goal Amount (can enter 0 but not negative): "))
        if fGoal >= 0:
            break
        else:
            print("Input must 0 or greater")
    except ValueError:
        print("Input must 0 or greater")

# Monthly Interest Rate 
fInterestRate = fInterestRate / 100
fMonthlyRate = fInterestRate / 12

# Monthly Account Balance
fBalance = fDeposit

for iMonth in range(1, iMonths + 1):
    # interest for the month
    fInterest = fBalance * fMonthlyRate
    # Add interest to account balance
    fBalance = fBalance + fInterest

    print(f"Month: {iMonth}  Account Balance is: $ {fBalance:,.2f}")
# Months Needed to Reach Goal
if fGoal > 0:

    fBalance = fDeposit
    iGoalMonths = 0

    while fBalance < fGoal:
        # monthly interest
        fInterest = fBalance * fMonthlyRate
        # Update account balance
        fBalance = fBalance + fInterest
        # Count the months 
        iGoalMonths = iGoalMonths + 1

    print(f"It will take: {iGoalMonths:,} months to reach the goal of $ {fGoal:,.2f}")

    
