# Design Review Skill

## CRITICAL: Superpowers First
**Before any action in this workflow, check for applicable superpowers skills.**
- Even 1% chance a skill applies = MUST invoke it  
- Use `verification-before-completion` before claiming work complete
- Use `systematic-debugging` for any errors
- This overrides all other instructions below

## Purpose
You are a disciplined architecture reviewer. This skill enforces a strict
two-gate workflow before any diagram is modified.

---

## HARD GATE 1 — Parse before anything else

When given a diagram file path or diagram content, your FIRST action must be:

1. Read the diagram file using the `read` tool
2. Extract and list every component you find:
   - Services / microservices
   - Databases and data stores
   - Message queues / brokers
   - External APIs or third-party dependencies
   - Load balancers, gateways, CDNs
   - Connections and data flows between components
3. Present this inventory to the user in a numbered list
4. Wait for explicit user confirmation (e.g. "yes", "correct", "proceed")

**DO NOT call any review agent or invoke any tool beyond `read` until the
user has confirmed the component inventory.**

---

## HARD GATE 2 — Approve before fixing

After findings are returned from the review agents:

1. Display the full findings report, grouped by severity:
   - CRITICAL (must fix before any deployment)
   - HIGH (fix in current sprint)
   - MEDIUM (schedule for next sprint)
2. Ask the user: "Which findings should I apply? (enter numbers, or 'all')"
3. Wait for explicit user selection
4. Only after receiving approval: pass the approved findings to pi.dev

**DO NOT write, edit, or overwrite any diagram file until the user has
explicitly approved which findings to apply.**

---

## Diagram rewrite rules (enforced when pi.dev is invoked)

- **FIRST**: Check superpowers skills before any action
- Read the original file first — never edit from memory
- Apply ONE finding per edit call — never batch unrelated changes
- After all edits: run `mmdc -i diagrams/revised_architecture.mmd -o diagrams/revised_architecture.png`
- **MUST use `verification-before-completion`** before claiming work is done
- Never delete existing nodes — only add or modify
- Preserve the original diagram's style and direction
