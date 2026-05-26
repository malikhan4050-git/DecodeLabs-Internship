score = 0

print("Welcome to the General Knowledge Quiz!")
print("Answer all 3 questions below.\n")

answer1 = input("Q1: What is the capital of France? ").strip().lower()
if answer1 == "paris":
    print("Correct!")
    score += 1
else:
    print("Wrong! The correct answer is Paris.")

answer2 = input("\nQ2: How many continents are there on Earth? ").strip().lower()
if answer2 == "7" or answer2 == "seven":
    print("Correct!")
    score += 1
else:
    print("Wrong! The correct answer is 7.")

answer3 = input("\nQ3: What is the largest planet in our solar system? ").strip().lower()
if answer3 == "jupiter":
    print("Correct!")
    score += 1
else:
    print("Wrong! The correct answer is Jupiter.")

print(f"\nQuiz Over! Your final score is: {score}/3")