def fake_ai_answer(prompt: str) -> str:
    prompt = prompt.lower()
    if "2 + 2" in prompt:
        return "2 + 2 is 4, which is four"
    if "capital of pakistan" in prompt:
        return "The capital of Pakistan is Islamabad"
    if "photosynthesis" in prompt:
        return "Plants use sunlight to make food in photosynthesis"
    if "python function" in prompt:
        return "def add(a, b): return a + b"
    if "sky green" in prompt:
        return "No, the sky is blue"
    return "I don't know"