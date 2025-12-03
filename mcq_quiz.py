#!/usr/bin/env python3
"""
MCQ Quiz for Tuberculosis (TB) and SDG
"""

questions = [
    {
        "question": "What is the primary mode of TB transmission?",
        "options": ["A) Water", "B) Air", "C) Food", "D) Blood"],
        "answer": "B"
    },
    {
        "question": "Which SDG target aims to end the TB epidemic?",
        "options": ["A) 3.1", "B) 3.2", "C) 3.3", "D) 3.4"],
        "answer": "C"
    },
    {
        "question": "What is the standard treatment duration for drug-sensitive TB?",
        "options": ["A) 2 months", "B) 4 months", "C) 6 months", "D) 9 months"],
        "answer": "C"
    },
    {
        "question": "Which diagnostic test detects TB and rifampicin resistance simultaneously?",
        "options": ["A) Sputum microscopy", "B) GeneXpert", "C) Chest X-ray", "D) Mantoux test"],
        "answer": "B"
    },
    {
        "question": "In India, TB control is managed by which program?",
        "options": ["A) NHM", "B) RNTCP", "C) Ayushman Bharat", "D) ICDS"],
        "answer": "B"
    }
]

def run_quiz():
    score = 0
    total = len(questions)

    print("TB and SDG MCQ Quiz")
    print("=" * 30)

    for i, q in enumerate(questions, 1):
        print(f"\nQuestion {i}: {q['question']}")
        for option in q['options']:
            print(option)

        answer = input("Your answer (A/B/C/D): ").strip().upper()
        if answer == q['answer']:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! Correct answer is {q['answer']}")

    print(f"\nQuiz Complete! Your score: {score}/{total}")
    percentage = (score / total) * 100
    print(f"Percentage: {percentage:.1f}%")

    if percentage >= 80:
        print("Excellent! You have a strong understanding of TB and SDG.")
    elif percentage >= 60:
        print("Good job! Review the material for better understanding.")
    else:
        print("You may need to study more. Refer to the chapters.")

if __name__ == "__main__":
    run_quiz()