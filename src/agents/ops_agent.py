import json
import re
from strands import Agent, tool
from src.models import get_model
from src.prompts.system_prompts import OPS_PROMPT


@tool
def ops_review(diagram_text: str) -> str:
    """
    Review an architecture diagram for operational readiness gaps.
    Returns a JSON array of findings with severity, component, issue, and fix.
    """
    agent = Agent(
        model=get_model(temperature=0.2),
        system_prompt=OPS_PROMPT,
    )
    response = str(agent(f"Review this architecture diagram:\n\n{diagram_text}"))

    try:
        json.loads(response)
    except json.JSONDecodeError:
        match = re.search(r"\[.*\]", response, re.DOTALL)
        if match:
            response = match.group(0)

    return response
