import os
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def ask_claude(system_prompt: str, user_prompt: str) -> str:
    response = client.messages.create(
        model=os.getenv("CLAUDE_MODEL", "claude-3-5-sonnet-latest"),
        max_tokens=700,
        temperature=0.2,
        system=system_prompt,
        messages=[
            {"role": "user", "content": user_prompt}
        ],
    )
    return response.content[0].text