import json
import re
from strands import Agent
from src.models import get_model
from src.prompts.system_prompts import SYNTHESIZER_PROMPT


def synthesize_findings(
    security_findings: str,
    scalability_findings: str,
    ops_findings: str,
) -> dict:
    """
    Merge findings from all three reviewers into a single severity-ranked report.
    Returns a dict with keys: summary, total_findings, critical, high, medium.
    """
    agent = Agent(
        model=get_model(temperature=0.1),
        system_prompt=SYNTHESIZER_PROMPT,
    )

    prompt = f"""Synthesize these three sets of architecture review findings:

SECURITY FINDINGS:
{security_findings}

SCALABILITY FINDINGS:
{scalability_findings}

OPS READINESS FINDINGS:
{ops_findings}

Merge, deduplicate, and rank by severity. Return the combined JSON report."""

    response = str(agent(prompt))

    # Parse the JSON response
    try:
        return json.loads(response)
    except json.JSONDecodeError:
        # Try to extract JSON object if wrapped in markdown
        match = re.search(r"\{.*\}", response, re.DOTALL)
        if match:
            return json.loads(match.group(0))
        raise ValueError(f"Synthesizer returned non-JSON response:\n{response}")
