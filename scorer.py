def score_answer(answer: str, expected_keywords: list) -> dict:
    answer_lower = answer.lower()
    found = []
    missing = []
    for word in expected_keywords:
        if word.lower() in answer_lower:
            found.append(word)
        else:
            missing.append(word)
    
    score = len(found) / len(expected_keywords) if expected_keywords else 0
    return {
        "score": round(score * 100),
        "found": found,
        "missing": missing,
        "passed": score == 1.0
    }