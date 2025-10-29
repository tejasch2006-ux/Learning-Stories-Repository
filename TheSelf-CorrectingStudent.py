# story1_self_learning_quiz.py
import json

questions = {
    "What is 2+2?": "4",
    "What is capital of France?": "Paris"
}

memory = {}

for q, a in questions.items():
    user_ans = input(q + " ")
    if user_ans.lower() == a.lower():
        print("✅ Correct!")
    else:
        print(f"❌ Wrong! The correct answer is {a}. I’ll remember your answer.")
        memory[q] = user_ans

with open("memory.json", "w") as f:
    json.dump(memory, f)
print("\n📘 Learned from your mistakes and saved them!")
