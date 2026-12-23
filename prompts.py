def build_prompt(text: str) -> str:
    return f"""
    Analyze the following text.

    1. Provide a short summary.
    2. Extract 3 key points.
    3. Provide a short helpful response.

    Return ONLY valid JSON in the following format:

    {{
        "summary": "Short summary",
        "key_points": ["Point 1", "Point 2", "Point 3"],
        "response": "Short helpful response"
    }}

    Text:
    {text}
    """