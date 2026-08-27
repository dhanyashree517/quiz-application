print("===== QUIZ APPLICATION =====")

score = 0

questions = [
    ("What is the capital of India?", "Delhi"),
    ("Which language is used for web page structure?", "HTML"),
    ("What is 5 + 7?", "12"),
    ("Which planet is known as the Red Planet?", "Mars"),
    ("What does CPU stand for?", "Central Processing Unit")
]

for question, answer in questions:
    print("\n" + question)
    user_answer = input("Your answer: ")

    if user_answer.lower() == answer.lower():
        print("Correct!")
        score += 1
    else:
        print("Wrong! The answer is", answer)

print("\n===== RESULT =====")
print("Your score:", score, "/", len(questions))

if score == len(questions):
    print("Excellent!")
elif score >= 3:
    print("Good job!")
else:
    print("Keep practicing!")
