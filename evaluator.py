import re

def evaluate_answer_advanced(answer, question):
    score = 0
    feedback = []

    answer_lower = answer.lower()

# Length 
    word_count = len(answer.split())
    if word_count > 30:
        score += 20
    else:
        feedback.append("Answer is too short, explain more")

# Relevance
    question_keywords = question.lower().split()
    match_count = sum(1 for word in question_keywords if word in answer_lower)

    if match_count > 2:
        score += 20
    else:
        feedback.append("Answer not fully relevant to question")

# Technical Keywords 
    tech_keywords = [
        "model", "data", "algorithm", "analysis",
        "system", "performance", "accuracy"
    ]

    tech_matches = sum(1 for word in tech_keywords if word in answer_lower)

    score += tech_matches * 5

    if tech_matches < 2:
        feedback.append("Add more technical terms")

# Sentence Quality 
    sentences = re.split(r'[.!?]', answer)
    if len(sentences) > 2:
        score += 20
    else:
        feedback.append("Use structured sentences")

    if "because" in answer_lower or "therefore" in answer_lower:
        score += 20
    else:
        feedback.append("Explain reasoning clearly")

    # Final score
    score = min(score, 100)

    # Final remark
    if score > 80:
        feedback.append("Excellent answer 💯")
    elif score > 60:
        feedback.append("Good, but can improve 👍")
    elif score > 40:
        feedback.append("Average answer ⚠️")
    else:
        feedback.append("Needs improvement ❌")

    return score, feedback