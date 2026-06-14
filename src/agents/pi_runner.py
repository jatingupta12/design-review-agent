import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent.parent


def invoke_pi(diagram_path: str, findings: list) -> str:
    """
    Call pi.dev in non-interactive print mode (-p) to rewrite the diagram.

    Args:
        diagram_path: relative path to the original diagram (e.g. diagrams/architecture.mmd)
        findings: list of approved finding dicts (each has component, issue, fix)

    Returns:
        stdout from pi as a string
    """
    # Build the findings as a clear numbered list for pi
    findings_text = "\n".join(
        f"{i + 1}. [{f['severity']}] {f['component']}: {f['fix']}"
        for i, f in enumerate(findings)
    )

    # Derive output path from input path
    output_mmd = diagram_path.replace("architecture.mmd", "revised_architecture.mmd")
    output_png = diagram_path.replace("architecture.mmd", "revised_architecture.png")

    prompt = f"""You are rewriting an architecture diagram. Follow these steps exactly:

1. Read the original diagram file: {diagram_path}
2. Copy its contents to a new file: {output_mmd}
3. Apply each of these approved fixes as separate edit operations:

{findings_text}

4. After all edits are applied, render the diagram:
   mmdc -i {output_mmd} -o {output_png}
   If mmdc is not installed, run: npm install -g @mermaid-js/mermaid-cli

5. Verify the output PNG exists:
   ls -lh {output_png}

6. Print a bullet-point summary of every change you made.

Important: Apply ONE fix per edit call. Never combine multiple changes."""

    print(f"\n[pi.dev] Invoking pi with {len(findings)} approved findings...")

    result = subprocess.run(
        ["pi", "-p", prompt],
        capture_output=True,
        text=True,
        cwd=str(PROJECT_ROOT),
    )

    if result.returncode != 0:
        print(f"[pi.dev] stderr: {result.stderr}", file=sys.stderr)

    return result.stdout
