#Kristy Forrette CIT-115-D03
#Planetary Weights Project
#Reflection = what you liked about this assignment? Being able to write my first program. Getting all of the concepts of chapter 2 together. Finally fixing errors.   
#Reflection = What you struggled with? It was very challenging for me. I am a visual/do it learner so reading for this was very dry. Needed real world practical examples. I had some files for testing that i couldn't access.
#Reflection = Explain formatting and output? I used f-strings to help formatting the columns and weights. It then displayed the user's name, weight on earth and then the total calculation of their earth weight and weight on each planet based on its gravity factor
#3 things you liked about the project
#1.It wore me out, lol! Very challenging. Means I learned a lot. 
#2.Interesting concept. Fun facts to have in your pocket.
#3.That it finally got done!!! On time!!!

MERCURY_FACTOR = 0.38
VENUS_FACTOR = 0.91
MOON_FACTOR = 0.165  # These are CONSTANTS: THE GRAVITY FACTOR - A person's earth weight is multiplied by this. The weights on each planet will change when you factor in each planet's specific gravity. 
MARS_FACTOR = 0.38
JUPITER_FACTOR = 2.34
SATURN_FACTOR = 0.93
URANUS_FACTOR = 0.92
NEPTUNE_FACTOR = 1.12
PLUTO_FACTOR = 0.066



#input asks a question that prompts a user to input info. The parentheses show what you are going to see for the input. The quotations show what exactly will be shown - word for word vs a function.
sNameKF = (input("what is your name?" )) 

#float denotes a number(s)with decimal points (weight can be whole or decimals) changes it to numerical vs text
fWeightKF = float(input("What is your weight on earth?" ))

print(sNameKF, "here are your weights on our solar system's planets:")

# the new weight is the gravity factor from Mercury times the Earth's weight
fNew_WeightKF = MERCURY_FACTOR * fWeightKF  

#f' = F string with the person's weight and 20/10 = column alignment(left/right)and .2f = 2 decimal places 
print(f'{"Weight on Mercury:":<20}{fNew_WeightKF:10.2f}')
fNew_WeightKF = VENUS_FACTOR * fWeightKF
print(f'{"Weight on VENUS:":<20}{fNew_WeightKF:10.2f}')
fNew_WeightKF = MOON_FACTOR * fWeightKF
print(f'{"Weight on Moon:":<20}{fNew_WeightKF:10.2f}')
fNew_WeightKF = MARS_FACTOR * fWeightKF
print(f'{"Weight on MARS:":<20}{fNew_WeightKF:10.2f}')
fNew_WeightKF = JUPITER_FACTOR * fWeightKF
print(f'{"Weight on JUPITER:":<20}{fNew_WeightKF:10.2f}')
fNew_WeightKF = SATURN_FACTOR * fWeightKF
print(f'{"Weight on SATURN:":<20}{fNew_WeightKF:10.2f}')
fNew_WeightKF = URANUS_FACTOR * fWeightKF
print(f'{"Weight on URANUS:":<20}{fNew_WeightKF:10.2f}')
fNew_WeightKF = NEPTUNE_FACTOR * fWeightKF
print(f'{"Weight on NEPTUNE:":<20}{fNew_WeightKF:10.2f}')
fNew_WeightKF = PLUTO_FACTOR * fWeightKF
print(f'{"Weight on PLUTO:":<20}{fNew_WeightKF:10.2f}')
















