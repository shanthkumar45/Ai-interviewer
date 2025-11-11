import json
import random
from evaluator import evaluate_answer

def load_questions(role):
    with open("question_bank.json", "r") as f:
        data = json.load(f)
    return data[role]

def get_expected_keywords(question):
    keywords = {
        "stack and queue": ["stack", "queue", "fifo", "lifo", "data structure"],
        "object-oriented programming": ["class", "object", "inheritance", "polymorphism", "encapsulation"],
        "design patterns": ["reuse", "structure", "behavior", "singleton", "factory"],
        "polymorphism": ["method overriding", "method overloading", "runtime", "compile time"],
        "TCP and UDP": ["connection", "reliable", "unreliable", "stream", "datagram", "packet"]
    }

    for key in keywords:
        if key in question.lower():
            return keywords[key]
    return []

def interview():
    print("\nWelcome to the AI Interviewer!")
    print("Role Selected: Software Engineer\n")

    questions = load_questions("software_engineer")
    score = 0

    for q in random.sample(questions, 3):
        print(f"\nQuestion: {q}")
        answer = input("Your Answer: ")

        expected_keywords = get_expected_keywords(q)
        ans_score, found_keywords, clarity = evaluate_answer(answer, expected_keywords)

        score += ans_score

        print("Feedback:")
        if found_keywords:
            print(f"✓ Good, you mentioned: {', '.join(found_keywords)}")
        else:
            print("⚠ Try to include more key concepts related to the question.")

        print(f"Clarity score (sentence structure): {clarity}")

    print("\nFinal Evaluation:")
    print(f"Your total score: {score}")
    if score >= 6:
        print("Great performance! You have strong understanding.")
    elif score >= 3:
        print("Decent, but you can improve your explanation clarity.")
    else:
        print("Needs practice. Try explaining concepts more clearly.")

if __name__ == "__main__":
    interview()
