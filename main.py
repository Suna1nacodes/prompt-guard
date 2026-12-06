from fastapi import FastAPI
import json
import time
from fake_ai import fake_ai_answer
from scorer import score_answer

app = FastAPI(title="Prompt Guard")

# Load tests
with open("tests.json") as f:
    TESTS = json.load(f)

@app.get("/")
def home():
    return {"message": "Prompt Guard is alive!", "total_tests": len(TESTS)}

@app.get("/run-tests")
def run_tests():
    results = []
    total_score = 0
    passed = 0
    
    for test in TESTS:
        start = time.time()
        answer = fake_ai_answer(test["prompt"])
        latency = round((time.time() - start) * 1000)  # in ms
        score_data = score_answer(answer, test["expected_keywords"])
        
        total_score += score_data["score"]
        if score_data["passed"]:
            passed += 1
            
        results.append({
            "id": test["id"],
            "prompt": test["prompt"],
            "category": test["category"],
            "answer": answer,
            "score": score_data["score"],
            "passed": score_data["passed"],
            "missing": score_data["missing"],
            "latency_ms": latency,
            "cost": 0.0  # fake AI is free
        })
    
    avg = round(total_score / len(TESTS)) if TESTS else 0
    
    return {
        "average_score": avg,
        "passed": passed,
        "total": len(TESTS),
        "results": results
    }