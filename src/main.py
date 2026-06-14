"""
AI Design Review Agent
======================
End-to-end flow:

  1. [Superpowers Gate 1]  Parse diagram → user confirms components
  2. [Strands]             Three specialist agents review in parallel
  3. [Strands]             Synthesizer merges and ranks findings
  4. [Superpowers Gate 2]  User approves which findings to fix
  5. [pi.dev]              Reads diagram, applies fixes, renders PNG

Run from project root:
    python -m src.main
    python -m src.main --diagram diagrams/architecture.mmd
"""

import argparse
import json
import sys
from pathlib import Path

from src.agents.gates import gate_1_confirm_components, gate_2_approve_findings
from src.agents.orchestrator import run_review
from src.agents.pi_runner import invoke_pi


def main():
    parser = argparse.ArgumentParser(description="AI Design Review Agent")
    parser.add_argument(
        "--diagram",
        default="diagrams/architecture.mmd",
        help="Path to the Mermaid diagram file (default: diagrams/architecture.mmd)",
    )
    parser.add_argument(
        "--skip-pi",
        action="store_true",
        help="Skip the pi.dev rewrite step (useful for testing the review only)",
    )
    args = parser.parse_args()

    diagram_path = Path(args.diagram)
    if not diagram_path.exists():
        print(f"Error: diagram file not found at '{diagram_path}'")
        sys.exit(1)

    diagram_text = diagram_path.read_text()

    print("\n╔══════════════════════════════════════════════╗")
    print("║       AI Design Review Agent — POC           ║")
    print("╚══════════════════════════════════════════════╝")
    print(f"\nDiagram: {diagram_path}")

    # ── GATE 1: Superpowers — confirm components ──────────────────────────────
    gate_1_confirm_components(diagram_text)

    # ── STRANDS: Parallel review + synthesis ──────────────────────────────────
    findings = run_review(diagram_text)

    # Print the full findings report
    print("\n" + "=" * 60)
    print("FINDINGS REPORT")
    print("=" * 60)
    print(json.dumps(findings, indent=2))

    # ── GATE 2: Superpowers — approve findings ────────────────────────────────
    approved = gate_2_approve_findings(findings)

    if args.skip_pi:
        print("\n[--skip-pi] Skipping pi.dev rewrite step.")
        print("Done. Approved findings saved to output/findings.json")
        return

    # ── PI.DEV: Rewrite the diagram ───────────────────────────────────────────
    output = invoke_pi(
        diagram_path=str(diagram_path),
        findings=approved,
    )

    print("\n[pi.dev output]")
    print(output)

    print("\n╔══════════════════════════════════════════════╗")
    print("║                   Done!                      ║")
    print("╚══════════════════════════════════════════════╝")
    print("\nOutputs:")
    print("  diagrams/revised_architecture.mmd — updated diagram source")
    print("  diagrams/revised_architecture.png — rendered diagram")
    print("  output/findings.json               — approved findings")


if __name__ == "__main__":
    main()
