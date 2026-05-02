import openai

def choose_model(prompt: str) -> str:
    tech_keywords = ["代码", "算法", "开发", "技术", "编程"]
    return "gpt-5.4" if any(k in prompt for k in tech_keywords) else "gpt-5.4-mini"

def run_task(prompt: str, max_tokens: int = 1000, temperature: float = 0.7) -> dict:
    model = choose_model(prompt)
    response = openai.ChatCompletion.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=max_tokens,
        temperature=temperature
    )
    answer = response.choices[0].message.content
    tokens_used = response.usage.total_tokens
    return {"model": model, "response": answer, "tokens_used": tokens_used}
