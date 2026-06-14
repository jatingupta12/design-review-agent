import concurrent.futures
from src.agents.security_agent import security_review
from src.agents.scalability_agent import scalability_review
from src.agents.ops_agent import ops_review
from src.agents.synthesizer import synthesize_findings


def run_review(diagram_text: str) -> dict:
    """
    Fan out to all three specialist reviewers in parallel using ThreadPoolExecutor,
    then synthesize the results into a single ranked findings report.

    Returns a dict with keys: summary, total_findings, critical, high, medium.
    """
    print("\n[Strands] Dispatching three specialist reviewers in parallel...")

    # Run all three reviews simultaneously
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
        future_security = executor.submit(
            security_review, diagram_text=diagram_text
        )
        future_scalability = executor.submit(
            scalability_review, diagram_text=diagram_text
        )
        future_ops = executor.submit(
            ops_review, diagram_text=diagram_text
        )

        security_result = future_security.result()
        print("[Strands] Security review complete")

        scalability_result = future_scalability.result()
        print("[Strands] Scalability review complete")

        ops_result = future_ops.result()
        print("[Strands] Ops review complete")

    print("\n[Strands] Synthesizing findings...")
    findings = synthesize_findings(
        security_findings=security_result,
        scalability_findings=scalability_result,
        ops_findings=ops_result,
    )

    print("[Strands] Synthesis complete")
    return findings
