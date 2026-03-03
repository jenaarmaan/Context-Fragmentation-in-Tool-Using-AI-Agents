<div align="center">
  <img src="logo.png" alt="ContextContinuity Logo" width="200"/>
  <h1>Context Continuity Tracker (CCT)</h1>
  <p><b>Structured Persistence for Multi-Step AI Agent Handoffs.</b></p>
  
  [![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
  [![Rich](https://img.shields.io/badge/Rich-Visuals-blue?style=for-the-badge)](https://github.com/Textualize/rich)
  [![Pydantic](https://img.shields.io/badge/Pydantic-Data--Validation-red?style=for-the-badge)](https://pydantic-docs.helpmanual.io/)
  [![Challenge](https://img.shields.io/badge/50--Day--AI--Challenge-Day%206-orange?style=for-the-badge)](https://github.com/jenaarmaan)
  
  <br/>
  
  **[VIEW PROTOTYPE DEMO](#visual-demo)** — *See context preservation in action!*
</div>

---

## 📖 Introduction

In complex agentic workflows, **Context Fragmentation** is the silent killer of reliability. When AI agents chain tools or sub-agents, critical user constraints often get "compressed" out of the prompt history, leading to inconsistent or incorrect actions in later steps.

**Context Continuity Tracker (CCT)** is a lightweight specialized layer that "pins" persistent intents and constraints, ensuring they survive across multi-tool handoffs without bloating the primary token window.

> "Don't just pass history; pass structured state."

## ✨ Core Capabilities

### 🧠 Phase 1: Structured Context Pinning
Instead of relying on fuzzy long-term memory, CCT extracts specific "Continuity Blocks" (e.g., dietary restrictions, budget limits, version requirements) and maintains them as high-priority persistent state.

### 🔍 Phase 2: Tool Handoff Injection
Automatically injects relevant persistent context into tool calls. When a `BookHotel` tool is called in Step 10, the "Vegan" constraint from Step 1 is automatically surfaced.

### 📈 Phase 3: Continuity Scoring
Includes a "Context Entropy" metric that measures how much critical information is preserved versus lost across the pipeline.

### 🛡️ Phase 4: Intent Guardrails
Verification layer that checks tool outputs against the original "Pinned Intents" to prevent constraint breakage during deep execution cycles.

---

## 🚀 Quick Start

### Prerequisites
- [Python](https://www.python.org/) (v3.9+)
- [pip](https://pip.pypa.io/)

### Installation
```bash
git clone https://github.com/jenaarmaan/Context-Continuity-Tracker.git
cd Context-Continuity-Tracker
pip install rich pydantic
```

### Running the Visual Demo
Execute the comparison script to see a side-by-side view of a Naive Agent vs. a CCT-Enabled Agent:
```bash
python demo.py
```

---

## 🏗️ Technical Architecture

CCT operates as a **Stateful Middleware** between the Agent and its Tools:

- **Extraction Layer**: Heuristically (or via LLM) identifies "Persistent Facts" in the dialogue.
- **Continuity Store**: A structured repository of `ContextBlocks` with importance scores.
- **Injection Layer**: Merges active constraints into the next tool's parameters.

```mermaid
graph TD
    A[User Input] --> B[Agent Logic]
    B --> C{Continuity Tracker}
    C -- Extract --> D[(Structured Context Store)]
    D -- Inject --> E[Tool Call]
    E --> F[Tool Output]
    F --> G[Constraint Verification]
    G --> H[Final Response]
```

---

## 📊 Visual Demo
The prototype demonstrates a **Travel Planner** scenario where a "Vegan" constraint is mentioned in Step 1 but needed for a hotel booking in Step 2.
- **Naive Agent**: Forgets the diet requirement during the hotel tool call.
- **CCT Agent**: "Pins" the requirement and ensures the hotel tool receives it.

---

## 🗺️ Roadmap
- [ ] LLM-based automatic fact extraction
- [ ] Vector-db integration for large-scale persistent context
- [ ] Support for LangChain/AutoGPT middleware integration
- [ ] Context Conflict Resolution (when constraints change)

## ⚖️ License
Distributed under the MIT License. See `LICENSE` for more information.

---
<div align="center">
  Built with ❤️ by <b> Armaan Jena </b> for the 50 Day AI Challenge.
</div>
