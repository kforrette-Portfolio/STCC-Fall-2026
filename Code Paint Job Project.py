#Kristy Forrette
#Paint Estimator
#Reflections: Liked: Working on the DEF statements
#   I struggled with the math part and getting the main set up correctly. Also file output (missed that or wasn't covered). 
#   A function is: DEF name of the function then any info/code you need to be assigned followed by a colon EX: DEF getAverageMPGKLF (iTotalMilesKLF, iTotalGallonsKLF):
#   iAverageMPGKLF = (iTotalMilesKLF / iTotalGallonsKLF)
#   2 reasons to code functions: 1. concentrates your code so they are not spelled out/reused in the main portion, 2. They can conmtain anything not just math/numeric values
#
#Variables:
#fWallSpaceKLF
#fPricePerGallonKLF
#fSquareFeetPerGallonKLF
#fLaborHoursPerGallonKLF
#fLaborChargesPerHourKLF
#sStateKLF
#sCustomerLastNameKLF
    
#Function to collect numeric input
    #def getFloatInput(sPromptKLF):
        #fAnswerKLF = float(input(sPromptKLF))
        #return fAnswerKLF

import math  #needed to import this for the math.ceil to work to round up my gallons of paint


def getFloatInput(sPromptKLF):  #original perimeter to the rest of the numeric values. So the input was correct
    while True:
        try:
            fAnswerKLF = float(input(sPromptKLF))

            if fAnswerKLF > 0:
               return fAnswerKLF
            else:
                print("Input must be positive")

        except ValueError:
            print("Input must be numeric")

def getGallonsOfPaint (fWallSpaceKLF, fSquareFeetPerGallonKLF):   #These are the functions to use in the main. 
    iTotalGallonsKLF = math.ceil(fWallSpaceKLF / fSquareFeetPerGallonKLF)  #Helps with the calculations so I can just use these instead of going through all of these one by one.
    return iTotalGallonsKLF                                                 # I struggled with these alittle bit, until i got the hang of it. 

def getLaborHours (iTotalGallonsKLF , fLaborHoursPerGallonKLF):
    fTotalLaborHoursKLF = (iTotalGallonsKLF * fLaborHoursPerGallonKLF)
    return fTotalLaborHoursKLF

def getLaborCost (fTotalLaborHoursKLF, fLaborChargesPerHourKLF):
    fTotalLaborCostKLF = (fTotalLaborHoursKLF * fLaborChargesPerHourKLF)
    return fTotalLaborCostKLF

def getPaintCost (iTotalGallonsKLF, fPricePerGallonKLF):
    fTotalPaintCostKLF = (iTotalGallonsKLF * fPricePerGallonKLF)
    return fTotalPaintCostKLF

def getSalesTax (sStateKLF):  #Used what I learned in the Grade Analyzer
    if sStateKLF == "CT":  #started with if so I could use elif for the others
        return .06
    elif sStateKLF == "MA":
        return .0625
    elif sStateKLF == "ME":
        return .085
    elif sStateKLF == "NH":
        return .0
    elif sStateKLF == "RI":
        return .07
    elif sStateKLF == "VT":
        return .06
    else:   #used this here to exclude it from the others. So anything chosen outside what i provided is 0
        return 0.0

def showCostEstimate (iTotalGallonsKLF, fTotalLaborHoursKLF, fTotalPaintCostKLF, fTotalLaborCostKLF, fTaxAmountKLF, fTotalCostKLF, sCustomerLastNameKLF):
    print(f"Gallons of paint: {iTotalGallonsKLF}")
    print(f"Hours of labor: {fTotalLaborHoursKLF:.1f}")   # I struggled with this as well, needed to look at the professor's output to see what was needed here
    print(f"Paint charges: ${fTotalPaintCostKLF:,.2f}")
    print(f"Labor charges: ${fTotalLaborCostKLF:,.2f}")
    print(f"Tax: ${fTaxAmountKLF:,.2f}")      
    print(f"Total Cost: ${fTotalCostKLF:,.2f}")      

def main():
    fWallSpaceKLF = getFloatInput("Enter wall space in square feet: ")   #Main needs to "return" the info from above
    
    fPricePerGallonKLF = getFloatInput("Enter paint price per gallon: $")
   
    fSquareFeetPerGallonKLF = getFloatInput("Enter feet per gallon: ")
    
    fLaborHoursPerGallonKLF = getFloatInput("How many labor hours per gallon: ")
   
    fLaborChargesPerHourKLF = getFloatInput("Enter the labor charge per hour: $")
    
    sStateKLF = input("State job is in: ").upper()

    sCustomerLastNameKLF = input("Customer Last Name: ")

    iTotalGallonsKLF = getGallonsOfPaint(fWallSpaceKLF, fSquareFeetPerGallonKLF)
    
    fTotalLaborHoursKLF = getLaborHours(iTotalGallonsKLF, fLaborHoursPerGallonKLF)
    
    fTotalLaborCostKLF = getLaborCost (fTotalLaborHoursKLF, fLaborChargesPerHourKLF)
   
    fTotalPaintCostKLF = getPaintCost (iTotalGallonsKLF, fPricePerGallonKLF)
    
    fSalesTaxRateKLF = getSalesTax(sStateKLF)

    fSubTotalKLF = fTotalPaintCostKLF + fTotalLaborCostKLF

    fTaxAmountKLF = fSubTotalKLF * fSalesTaxRateKLF

    fTotalCostKLF = fSubTotalKLF + fTaxAmountKLF

    showCostEstimate(iTotalGallonsKLF, fTotalLaborHoursKLF, fTotalPaintCostKLF, fTotalLaborCostKLF, fTaxAmountKLF, fTotalCostKLF, sCustomerLastNameKLF)#Looked at the output to determine 

main()

