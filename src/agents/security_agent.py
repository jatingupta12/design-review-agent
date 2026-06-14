import json
from strands import Agent, tool
from src.models import get_model
from src.prompts.system_prompts import SECURITY_PROMPT


@tool
def security_review(diagram_text: str) -> str:
    """
    Review an architecture diagram for security vulnerabilities.
    Returns a JSON array of findings with severity, component, issue, and fix.
    """
    agent = Agent(
        model=get_model(temperature=0.2),
        system_prompt=SECURITY_PROMPT,
    )
    response = str(agent(f"Review this architecture diagram:\n\n{diagram_text}"))

    # Validate it's parseable JSON before returning
    try:
        json.loads(response)
    except json.JSONDecodeError:
        # Extract JSON array if wrapped in markdown code blocks
        import re
        match = re.search(r"\[.*\]", response, re.DOTALL)
        if match:
            response = match.group(0)

    return response
