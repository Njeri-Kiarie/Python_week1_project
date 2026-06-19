<<<<<<< HEAD
import random

# Creating the questions in lists and dictionaries

questions = [
    {
        "Q" : "Which of the following is the fibonacci sequence ?",
        "choices" : ["a. 2, 4, 6, 8, ...", "b. 1, 3, 7, 11, ...", "c. None of the Above", "d. 0, 1, 1, 2, 3, ...]"],
        "answer" : "d"

    },
    {
         "Q" : "Corona virus was an outbreak in 2020 TRUE or FALSE ?",
        "choices" : ["a. TRUE", "b. FALSE"],
        "answer" : "a"
    },
    {
        "Q" : "The following are list operations, which one is NOT?",
        "choices" : ["a. stop", "b. append", "c. reverse", "d. pop"],
        "answer" : "a"
    },
    {
        "Q" :"Which one is an assignment operator ?",
        "choices" : ["a. *=", "b. AND", "c. /", "d. %" ],
        "answer" : "a"

    }
]

random.shuffle(questions) #This will change the order in which the questions are ordered whenever the quiz is refreshed

# Setting the initial score as 0 before any questions are answered
score = 0

#Creating a nested loop for the questions and assigning each question a variable to ensure the loop goes through each question
for quiz in questions:
    print("\n" + quiz["Q"])

    for choice in quiz["choices"]:
        print(choice)

# Collecting the input answer among the choices given
    answer = input("Enter a, b, c or d: ")


# Using the IF statement to check if the answer entered is correct
    if answer == quiz["answer"]:
        print("Your answer is Correct!")
        score += 1  # Increases the score from the initial score to award a mark
    else:
        print("Your answer is Wrong")

# To display the final score once the loop is complete
print(f"Your final score is {score}/{len(questions)}")

# To convert the score and give feedback using if-elif 
percentage_score = (score / len(questions))* 100

if percentage_score >= 75:
    print(percentage_score, "%")
    print("Excellent")
elif percentage_score >= 55:
    print(percentage_score, "%")
    print("Good")
else:
    print(percentage_score, "%")
    print("Try Again")
=======
print("Hello world")
>>>>>>> 2873a471dbe5bab4dfc6a45b85209a15f77a1e8d
