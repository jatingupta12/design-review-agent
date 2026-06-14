import json


def gate_1_confirm_components(diagram_text: str) -> None:
    """
    HARD GATE 1 (Superpowers): Parse the diagram and confirm components
    with the user before dispatching any review agents.
    """
    print("\n" + "=" * 60)
    print("GATE 1 — Component Inventory")
    print("=" * 60)
    print("\nHere is the diagram being reviewed:\n")
    print(diagram_text)
    print("\nPlease confirm this is the correct diagram to review.")
    print("Type 'yes' to proceed, or 'no' to exit.\n")

    while True:
        answer = input("Confirm? [yes/no]: ").strip().lower()
        if answer in ("yes", "y"):
            print("\n[Gate 1 passed] Dispatching review agents...\n")
            return
        elif answer in ("no", "n"):
            print("Exiting. Please update the diagram and try again.")
            raise SystemExit(0)
        else:
            print("Please type 'yes' or 'no'.")


def gate_2_approve_findings(findings: dict) -> list:
    """
    HARD GATE 2 (Superpowers): Show the findings report and get user approval
    for which findings pi.dev should apply.

    Returns a list of approved finding dicts.
    """
    print("\n" + "=" * 60)
    print("GATE 2 — Review Findings Approval")
    print("=" * 60)
    print(f"\nSummary: {findings.get('summary', 'N/A')}")
    print(f"Total findings: {findings.get('total_findings', 0)}\n")

    all_findings = []
    index = 1

    for severity in ("critical", "high", "medium"):
        group = findings.get(severity, [])
        if not group:
            continue
        print(f"── {severity.upper()} ──")
        for f in group:
            print(f"  [{index}] {f['component']}: {f['issue']}")
            print(f"      Fix: {f['fix']}")
            f["_index"] = index
            all_findings.append(f)
            index += 1
        print()

    if not all_findings:
        print("No findings returned. Nothing to apply.")
        raise SystemExit(0)

    print("Which findings should pi.dev apply?")
    print("Enter numbers separated by commas (e.g. 1,3,4), or 'all', or 'none'.\n")

    while True:
        answer = input("Your selection: ").strip().lower()

        if answer == "all":
            approved = all_findings
            break
        elif answer == "none":
            print("No findings selected. Exiting.")
            raise SystemExit(0)
        else:
            try:
                selected_indices = {int(x.strip()) for x in answer.split(",")}
                approved = [f for f in all_findings if f["_index"] in selected_indices]
                if not approved:
                    print("No valid numbers found. Try again.")
                    continue
                break
            except ValueError:
                print("Invalid input. Enter numbers, 'all', or 'none'.")

    # Clean up internal index before passing to pi_runner
    for f in approved:
        f.pop("_index", None)

    print(f"\n[Gate 2 passed] {len(approved)} finding(s) approved for remediation.\n")

    # Save approved findings to output/findings.json
    with open("output/findings.json", "w") as fp:
        json.dump({"approved": approved}, fp, indent=2)
    print("[Saved] output/findings.json")

    return approved
