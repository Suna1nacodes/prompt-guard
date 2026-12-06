# 🛡️ Prompt Guard - AI Report Card

Test any AI model with 50 questions. Get score, PASS/FAIL, speed - like a report card for robots.

**Live Result: Average Score 100% | Passed: 50/50**

![Demo](https://img.shields.io/badge/Tests-50%2F50-green) ![Python](https://img.shields.io/badge/Python-3.10-blue) ![FastAPI](https://img.shields.io/badge/FastAPI-Yes-black)

## 🎥 Demo

1. Run the server (see below)
2. Open `http://127.0.0.1:8000/app`
3. Click **Run All Tests**
4. See 50 cards with PASS/FAIL

## ❓ Problem

AI models change every week. A prompt that worked yesterday can fail today. Companies have no way to know if their AI got dumber.

## 💡 Solution

Prompt Guard is a test harness:
1. `tests.json` = 50 questions (math, geography, science, coding, logic)
2. AI answers each question
3. `scorer.py` checks if answer has the right keywords -> gives 0-100 score
4. Dashboard shows PASS / FAIL + missing words + speed

## 🧠 How It Works
