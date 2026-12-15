#Kristy Forrette
#Temp Converter Project
        #Reflection:
#What I liked about the assignment?  The practical uses of the if/elif/else statements. 

#What I struggled with?  The math portion and the indentions of the different if, elif, and else nested statements. 

#How the if/elif/else works and how they differ?   if = this is true/correct move forward / elif = a combo of else/if if the first wasn't true check this and move forward / else = if nothing was true do this.
#They differ because if is a singular check that moves on. The elif is another check to go through the series of if items to find the next step forward.
#else is if all else fails, do this and/or you could end the program. 

#Which one did I code for this assignment? all three

#Three things I learned on this assignment?
#1. Nesting
#2. if, elif and else statements
#3. a cool way to convert Fahrenheit and Celsius


print("Welcome, my name is Kristy")

fTempKLF = float(input("Please enter the temperature: "))  #prompt for temp/ using float because of the decimals
sUnitKLF = input("Enter F for Fahrenheit or C for Celsius: ")  #prompt for Fahrenheit vs Celsius
if sUnitKLF == "F" or sUnitKLF == "f": #for fahrenheit
    if fTempKLF > 212: # for temp greater than 212, error out
        print("Temp can not be greater than 212 F")
        raise SystemExit #Will go out after your error message. Exits the system/conversion 
    else:
        print(f"your Celsius conversion is {(5.0/9) * (fTempKLF -32):.1f}") #used the formula provided in the instructions to convert
elif sUnitKLF == "C" or sUnitKLF == "c": #for Celsius
    if fTempKLF > 100: # for temp greater than  100, error out
        print("Temp can not be greater than 100 C")
        raise SystemExit #Will go out after your error message. Exits the system/conversion 
    else:
        print(f"your Fahrenheit conversion is {((9.0/5)*fTempKLF)+32:.1f}") #used the formula provided in the instructions to convert
else:
    print("Enter a F or C") #instruction if anything other than an F,f or C,c was used
    raise SystemExit  #Will go out after your error message. Exits the system/conversion 
