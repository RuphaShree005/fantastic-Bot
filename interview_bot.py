import random

questions = {
    "data analyst": [
        "What is data cleaning?",
        "Explain difference between SQL JOINs",
        "What is data visualization?"
    ],
    "machine learning": [
        "What is overfitting?",
        "Explain bias vs variance",
        "What is supervised learning?"
    ],
    "software developer": [
        "What is OOP?",
        "Explain REST API",
        "What is Git?"
    ]
}

def get_question(role):
    role = role.lower()
    if role in questions:
        return random.choice(questions[role])
    return "Tell me about yourself"