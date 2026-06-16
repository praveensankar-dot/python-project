#python quiz
print("Welcome to the Python quiz!")
question =["How many elements are in the periodic table?", "which animal lays the largest eggs?", "what is the most abundant gas in the earth's atmosphere?",
           "what is the largest planet in our solar system?","how many bones are in the human body?"]
options = [["a. 118", "b. 120", "c. 115", "d. 110"], ["a. ostrich", "b. emu", "c. kiwi", "d. cassowary"], ["a. oxygen", "b. nitrogen", "c. carbon dioxide", "d. argon"], ["a. earth", "b. jupiter", "c. saturn", "d. neptune"], ["a. 206", "b. 208", "c. 204", "d. 210"]]
answers = ["a", "a", "b", "b", "a"]
gusses = []
score = 0
question_num = 0
for question in question:
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print(question)
    for option in options[question_num]:
        print(option)
    guses=input("Enter (a, b,c, or d): ").lower()
    gusses.append(guses)
    if gusses[question_num] == answers[question_num]:
        score += 1
        print("Correct!")
    else:    
        print("Wrong!")
        print(f"{answers[question_num]} is the correct answer.")
    question_num += 1
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("results")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

print(f"answers: {answers}")
print(f"gusses: {gusses}")
score = int((score / question_num) * 100)
print(f"your score is: {score}%")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
