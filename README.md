# AI Design Review Agent — Demo

An agentic architecture review system using **AWS Strands**, **pi.dev**, and **Superpowers**.

## What it does

**An integrated AI architecture review system** combining three powerful tools:
- **🎯 Superpowers**: Enforces rigorous workflow discipline and verification standards
- **🧠 AWS Strands**: Provides parallel AI specialist analysis and findings synthesis  
- **⚡ pi.dev**: Performs surgical diagram edits and renders final output

**High-level flow:**
1. **Superpowers Gate 1** → Parse diagram → User confirms components
2. **Strands Orchestration** → Three AI specialists review in parallel (Security, Scalability, Ops)
3. **Strands Synthesis** → Merge and rank findings by severity
4. **Superpowers Gate 2** → User approves which findings to apply
5. **pi.dev Execution** → Read diagram → Apply surgical edits → Render PNG → Verify completion

---

## Detailed System Interactions

### Stage 1: Superpowers Gate 1 (Component Confirmation)

```
┌───────────────────────────────────┐
│             SUPERPOWERS               │
│ ┌─────────────────────────────┐ │
│ │ design-review.SKILL.md     │ │
│ │ • Read diagram file         │ │
│ │ • Parse components          │ │
│ │ • Present inventory         │ │
│ │ • HARD GATE: User must      │ │
│ │   confirm before proceeding │ │
│ └─────────────────────────────┘ │
└───────────────────────────────────┘
                    │
                    ↓ (User approves: "yes")
```

**Superpowers Role**: Enforces disciplined workflow - NO analysis happens until user explicitly confirms the component inventory is correct.

### Stage 2: Strands Parallel Analysis

```
┌────────────────────────────────────────────────────────────┐
│                        AWS STRANDS                              │
│ ┌───────────────────┐  ┌───────────────────┐  ┌───────────────────┐ │
│ │  Security Agent   │  │  Scalability    │  │  Ops Agent     │ │
│ │  @tool decorator  │  │  Agent          │  │  @tool         │ │
│ │                   │  │  @tool          │  │  decorator     │ │
│ │ • Auth gaps       │  │                │  │               │ │
│ │ • Data exposure   │  │ • Single points  │  │ • Observability │ │
│ │ • Service-to-svc  │  │   of failure     │  │ • Health checks │ │
│ │   communication  │  │ • Load balancing │  │ • Deployment    │ │
│ │ • Missing WAF     │  │ • Circuit break. │  │   strategies    │ │
│ └───────────────────┘  └───────────────────┘  └───────────────────┘ │
│                           │                            │
│                     ThreadPoolExecutor                     │
│                    (3 agents in parallel)                  │
│                           │                            │
│                           ↓                            │
│ ┌─────────────────────────────────────────────────────┐ │
│ │                 Synthesizer Agent                    │ │
│ │ • Merge all findings from 3 agents                │ │
│ │ • Deduplicate overlapping issues                  │ │
│ │ • Rank by severity: CRITICAL → HIGH → MEDIUM       │ │
│ │ • Generate executive summary                       │ │
│ └─────────────────────────────────────────────────────┘ │
└────────────────────────────────────────────────────────────┘
                                │
                                ↓ (Structured JSON output)
```

**Strands Role**: AI-powered analysis engine. Uses specialized prompts and parallel execution to provide comprehensive, expert-level architectural review.

### Stage 3: Superpowers Gate 2 (Findings Approval)

```
┌─────────────────────────────────────────────┐
│                SUPERPOWERS                   │
│ ┌─────────────────────────────────────┐ │
│ │       Findings Approval Gate        │ │
│ │                                  │ │
│ │ • Display findings by severity    │ │
│ │   ── CRITICAL (1 finding)         │ │
│ │   ── HIGH (7 findings)            │ │
│ │   ── MEDIUM (5 findings)          │ │
│ │                                  │ │
│ │ • User selects which to apply:    │ │
│ │   "1,3,5" or "all" or "none"     │ │
│ │                                  │ │
│ │ • HARD GATE: NO editing until     │ │
│ │   explicit approval               │ │
│ └─────────────────────────────────────┘ │
└─────────────────────────────────────────────┘
                        │
                        ↓ (Approved findings list)
```

**Superpowers Role**: Human-in-the-loop control. Prevents automated systems from making unauthorized changes to architecture.

### Stage 4: pi.dev Surgical Editing

```
┌──────────────────────────────────────────────────────────────┐
│                         PI.DEV                                │
│                                                               │
│ ┌───────────────────────────────────────────────────────┐ │
│ │ SUPERPOWERS Integration: AGENTS.md enforces       │ │
│ │ • Check applicable skills FIRST                   │ │
│ │ • Use verification-before-completion mandatory    │ │
│ │ • Use systematic-debugging for any errors         │ │
│ └───────────────────────────────────────────────────────┘ │
│ │                                                  │
│ ↓                                                  │
│                                                               │
│ 1. 📝 read("diagrams/architecture.mmd")                      │
│ 2. 🗋 write("diagrams/revised_architecture.mmd", content)   │
│ 3. For each approved finding:                                 │
│    │                                                            │
│    └── ✏️ edit(finding.oldText → finding.newText)              │
│                                                               │
│ 4. 🎨 render: mmdc -i revised.mmd -o revised.png              │
│ 5. ✅ verify: ls -lh revised.png (file exists, size check)    │
│ 6. 📄 summary: List all changes applied                        │
└──────────────────────────────────────────────────────────────┘
```

**pi.dev Role**: Precision editing engine. Receives structured findings and applies them as surgical, atomic changes while following superpowers discipline.

### Integration Points

🔗 **Strands → pi.dev**: JSON findings format with `component`, `issue`, `fix` fields
🔗 **Superpowers → Strands**: Workflow gates prevent execution without explicit approval  
🔗 **Superpowers → pi.dev**: `AGENTS.md` enforces skill usage and verification standards
🔗 **pi.dev → Superpowers**: `verification-before-completion` proves work actually completed

---

## Setup

### 1. Install Python dependencies

```bash
cd /Users/jatingupta/PycharmProjects/design-review-agent
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Install pi.dev

```bash
curl -fsSL https://pi.dev/install.sh | sh
```

Verify: `pi --version`

### 3. Install Mermaid CLI (for diagram rendering)

```bash
npm install -g @mermaid-js/mermaid-cli
```

Verify: `mmdc --version`

### 4. Add your Anthropic API key

Edit `.env`:
```
ANTHROPIC_API_KEY=sk-ant-your-real-key-here
```

### 5. Authenticate pi.dev with Anthropic

```bash
cd /Users/jatingupta/PycharmProjects/design-review-agent
pi
# Inside pi, type: /login
# Select Anthropic and follow the OAuth flow
# Then type: /trust
# Then exit with Ctrl+C
```

---

## Run

```bash
# Full run (review + pi.dev rewrite)
python -m src.main

# Use a custom diagram
python -m src.main --diagram diagrams/architecture.mmd

# Review only (skip the pi.dev rewrite step)
python -m src.main --skip-pi

# Run Strands agents directly (bypass gates)
python3 -c "import sys; sys.path.append('src'); from src.agents.orchestrator import run_review; from pathlib import Path; print(run_review(Path('diagrams/architecture.mmd').read_text()))"
```

### Current Limitations

⚠️ **Interactive Gates Block Full Automation**: The system requires human input at two points:
- **Gate 1**: User must confirm component inventory  
- **Gate 2**: User must approve which findings to apply

**To enable full automation**, you would need to add:
```python
# Add to main.py
parser.add_argument("--auto-approve", action="store_true", 
                   help="Auto-approve all findings without user gates")

# Modify gates.py
if auto_approve:
    return  # Skip user confirmation
else:
    answer = input("Confirm? [yes/no]: ")
```

**Then run fully automated:**
```bash
python -m src.main --auto-approve  # End-to-end AI pipeline
```

---

## Project structure

```
design-review-agent/
├── .env                          # Your API key (git-ignored)
├── .pi/
│   ├── settings.json             # pi.dev config (headless trust)
│   └── skills/
│       └── design-review.SKILL.md  # Superpowers hard gates
├── AGENTS.md                     # pi.dev project instructions
├── requirements.txt
├── diagrams/
│   ├── architecture.mmd          # Input diagram (edit this)
│   ├── revised_architecture.mmd  # Output (written by pi.dev)
│   └── revised_architecture.png  # Rendered output (written by pi.dev)
├── output/
│   └── findings.json             # Approved findings report
└── src/
    ├── main.py                   # Entry point
    ├── models.py                 # Shared AnthropicModel
    ├── agents/
    │   ├── orchestrator.py       # Parallel fan-out (Strands)
    │   ├── security_agent.py     # Security reviewer (Strands @tool)
    │   ├── scalability_agent.py  # Scalability reviewer (Strands @tool)
    │   ├── ops_agent.py          # Ops reviewer (Strands @tool)
    │   ├── synthesizer.py        # Findings merger (Strands)
    │   ├── pi_runner.py          # pi.dev subprocess wrapper
    │   └── gates.py              # Human-in-the-loop approval prompts
    └── prompts/
        └── system_prompts.py     # All agent system prompts
```

---

## Tool responsibilities

| Tool | Primary Role | Integration Points | Enforcement |
|---|---|---|---|
| **🎯 Superpowers** | Workflow discipline & verification | • Hard gates at stages 1 & 3<br>• Skill enforcement in `AGENTS.md`<br>• Verification requirements | • No analysis without user approval<br>• No editing without findings approval<br>• No completion claims without verification |
| **🧠 AWS Strands** | AI-powered architectural analysis | • Receives approved diagrams from Gate 1<br>• Delivers findings to Gate 2<br>• Uses `@tool` decorators for modularity | • Three specialist agents in parallel<br>• Structured JSON output format<br>• Severity-based ranking |
| **⚡ pi.dev** | Surgical diagram editing & rendering | • Receives approved findings from Gate 2<br>• Follows `AGENTS.md` instructions<br>• Must use superpowers skills | • One edit per finding (atomic changes)<br>• Exact text matching for edits<br>• Mandatory verification before completion claims |

### System Design Principles

🛡️ **Defense in Depth**: Multiple verification layers prevent unauthorized changes  
⚙️ **Separation of Concerns**: Each tool handles its expertise area  
🔄 **Structured Handoffs**: Clear data contracts between system boundaries  
📈 **Auditability**: Every change is traced and verified  
🧠 **AI + Human**: AI provides analysis, humans provide judgment and approval
