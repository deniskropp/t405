# t405 - Master Sacred Rite System

End-to-end Meta-Playbook and orchestration repository for **Sacred Rites** in the Aetheria OS ecosystem.

This repository implements the `MasterRiteSystem` Meta-Playbook, covering:

- Rite Design & Hardening (to v1.5)
- Protocol Export (MCP, TypeScript, CLI)
- Concordium Registration
- MCP Server Generation
- Hugging Face Space Deployment (Gradio Playground)
- Runtime Rite Execution with RTA v2.1

## Repository Structure

```
t405/
├── README.md
├── kicklang/
│   └── MasterRiteSystem.kicklang
├── src/
│   ├── rites/                    # Rite definitions
│   ├── mcp/                      # MCP Server (TypeScript)
│   ├── orchestration/            # Python orchestration
│   └── deployment/               # HF deployment helpers
├── playground/                   # Gradio MCP Playground
├── scripts/                      # Utility scripts
└── requirements.txt
```

## Quick Start

### 1. Clone the repository
```bash
git clone https://github.com/deniskropp/t405.git
cd t405
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Gradio Playground
```bash
cd playground
python app.py
```

## Master Meta-Playbook

The core orchestration logic is defined in:

- `kicklang/MasterRiteSystem.kicklang`

This playbook unifies:
- `RiteLifecycle`
- `RiteExecution`
- `MCPHFDeployment`

## Current Rites

- **Rite of Ascension v1.5** (Production-grade release workflow)
- **Rite of Initiation v1.5** (Employee onboarding workflow)

Both are registered in Concordium and exposed via MCP.

## Next Steps

- Harden Rite of Stewardship v1.5
- Harden Rite of Restoration v1.5
- Full Python orchestration engine
- Integration with real RTA runtime

## Author

Denis Oliver Kropp (@DeniOliK)

Part of the Aetheria OS meta-infrastructure.