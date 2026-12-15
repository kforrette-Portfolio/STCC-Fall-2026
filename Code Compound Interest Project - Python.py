#Kristy Forrette
#CIT-115
#Code Compound Interest Project
#How many months will it take to reach a savings goal? 

while True:
    try:
        fDepositKLF = float(input("What is the original deposit(positive value): "))# asking for the deposit

        if fDepositKLF > 0: # is the number numeric and over zero
            break # exits the loop
        else:
            print("Input must be a positive numeric value")# error message for numbers below zero or negative numbers

    except ValueError:
            print("Input must be a positive numeric value")# error message for letters or other non numeric entries


while True:
    try:
        fInterestRateKLF = float(input("What is the interest rate(positive value): "))# asking for the annual interest rate

        if fInterestRateKLF > 0: # is ther number numeric and over zero
            break # exits the loop
        else:
            print("Input must be a positive numeric value")# error message for numbers below zero or negative numbers

    except ValueError:
            print("Input must be a positive numeric value")# error message for letters or other non numeric entries


while True:
    try:
        iMonthsKLF = int(input("What is the number of months(positive value): "))# asking for the number of months

        if iMonthsKLF > 0: # is ther number numeric and over zero
            break # exits the loop
        else:
            print("Input must be a positive numeric value")# error message for numbers below zero or negative numbers

    except ValueError:
            print("Input must be a positive numeric value")# error message for letters or other non numeric entries

while True:
    try:
        fGoalKLF = float(input("What is the goal amount(can enter 0 but not negative): "))# asking for a savings goal

        if fGoalKLF >= 0: # is the number zero or greater
            break # exits the loop
        else:
            print("Input must be 0 or greater")# error message for negative numbers 

    except ValueError:
            print("Input must be 0 or greater")# error message for letters or other non numeric entries

fAnnualRateKLF = fInterestRateKLF / 100 #Annual interest rate to a decimal
fMonthlyRateKLF = fAnnualRateKLF / 12  #calculate the monthly interest rate

#these next sections were hard and I needed help with them

fAccountBalanceKLF = fDepositKLF #starting account balance
for iMonthKLF in range (1, iMonthsKLF +1):
    fMonthlyInterestKLF = fAccountBalanceKLF * fMonthlyRateKLF #monthly interest
    fAccountBalanceKLF = fAccountBalanceKLF + fMonthlyInterestKLF #updates account balance
    print(f"Month: {iMonthKLF} Account Balance is: ${fAccountBalanceKLF:,.2f}")#what the new account balance is

# Set the starting balance and month counter for the savings goal
fGoalBalanceKLF = fDepositKLF
iGoalMonthsKLF = 0

# Calculate how many months it takes to reach the savings goal
while fGoalBalanceKLF < fGoalKLF: 
    fMonthlyInterestKLF = fGoalBalanceKLF * fMonthlyRateKLF
    fGoalBalanceKLF = fGoalBalanceKLF + fMonthlyInterestKLF
    iGoalMonthsKLF = iGoalMonthsKLF + 1

# Display the number of months needed to reach the goal
if fGoalKLF > 0:
    print(f"It will take: {iGoalMonthsKLF:,} months to reach the goal of ${fGoalKLF:,.2f}")
    


    

