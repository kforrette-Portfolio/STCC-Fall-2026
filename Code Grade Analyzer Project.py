#Kristy Forrette
#Code Grade Analyzer
#Reflection: 1. I liked the complexity and learning of this assignment (alot of coding, lol). 2. I struggled with the ELSE and IF for the scores. That was a little hairy. 3. I started from the top and worked down.
#I assumed the first test score was the lowest and then it was compared to the rest of the scores moving down. IF statements were needed for the three remaining scores.
#The iLowestScoreKLF would change based on the score compared to the previous one. 
#3 things I learned: 1. Patience and try, try again. 2. Joe's meetings on Wednesdays help a lot. 3. This one was hard. Perseverance. Using IF, ELIF and ELSE 


#no loops#
sStudentNameKLF = input("Enter student's name: ")  #String asking for the students name
iFirstTestScoreKLF = int(input("Enter first test score: "))  #Intger asking for theb test scores
iSecondTestScoreKLF = int(input("Enter second test score: "))
iThirdTestScoreKLF = int(input("Enter third test score: "))
iFourthTestScoreKLF = int(input("Enter fourth test score: "))

if iFirstTestScoreKLF < 0 or iSecondTestScoreKLF < 0 or iThirdTestScoreKLF < 0 or iFourthTestScoreKLF < 0:
    print("Test scores must be greater than 0")
    exit()  #Making sure trhe scores are over 0
sDropChoiceKLF = input("Do you wish to drop the lowest grade Y or N?: ")  #asking if they want to drop the lowest score
if sDropChoiceKLF != "Y" and sDropChoiceKLF != "N":  #making sure the Y and N is in caps
    print("Enter Y or N to drop the lowest grade")  # printg that statement
    exit()

if sDropChoiceKLF == "N":  #if N is chosen you would just average the 4 scores
  fFourScoreAverageKLF =(iFirstTestScoreKLF + iSecondTestScoreKLF + iThirdTestScoreKLF + iFourthTestScoreKLF) / 4
  fAverageKLF = fFourScoreAverageKLF
else:  # if Y is chosen you need to compare the scores stating with the first score to see which one is the lowest
    iLowestScoreKLF = iFirstTestScoreKLF
    if iSecondTestScoreKLF < iLowestScoreKLF:
        iLowestScoreKLF = iSecondTestScoreKLF
    if iThirdTestScoreKLF < iLowestScoreKLF:
        iLowestScoreKLF = iThirdTestScoreKLF
    if iFourthTestScoreKLF < iLowestScoreKLF:
        iLowestScoreKLF = iFourthTestScoreKLF
    fThreeScoreAverageKLF = (iFirstTestScoreKLF + iSecondTestScoreKLF + iThirdTestScoreKLF + iFourthTestScoreKLF - iLowestScoreKLF) /3  # when you get the lowest score you drop it and average the rest of the 3 left
    fAverageKLF = fThreeScoreAverageKLF

if fAverageKLF >= 97.0:  #creating the scores per letter grade (used the graph provided in the instructions)
    sLetterGradeKLF = "A+"
elif fAverageKLF >= 94.0:
    sLetterGradeKLF = "A"
elif fAverageKLF >= 90.0:
    sLetterGradeKLF = "A-"
elif fAverageKLF >= 87.0:
    sLetterGradeKLF = "B+"
elif fAverageKLF >= 84.0:
    sLetterGradeKLF = "B"
elif fAverageKLF >= 80.0:
    sLetterGradeKLF = "B-"
elif fAverageKLF >= 77.0:
    sLetterGradeKLF = "C+"
elif fAverageKLF >= 74.0:
    sLetterGradeKLF = "C"
elif fAverageKLF >= 70.0:
    sLetterGradeKLF = "C-"
elif fAverageKLF >= 67.0:
    sLetterGradeKLF = "D+"
elif fAverageKLF >= 64.0:
    sLetterGradeKLF = "D"
elif fAverageKLF >= 60.0:
    sLetterGradeKLF = "D-"
else:
    sLetterGradeKLF = "F" # everything below 60.00 is an automatic F

print(f"{sStudentNameKLF} test average is: {fAverageKLF:.1f}") #Print the statement as advised
print(f"Letter Grade for the test is: {sLetterGradeKLF}")  #print statement as advised
