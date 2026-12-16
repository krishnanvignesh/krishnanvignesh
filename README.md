<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg" />
  <img alt="Vignesh Anand Krishnan — Senior AI and Systems Engineer" src="assets/banner-dark.svg" width="100%" />
</picture>

<p align="center">
  <a href="https://krishnanvignesh.github.io/"><strong>Personal Website &amp; Case Studies</strong></a> ·
  <a href="https://krishnanvignesh.github.io/courtroom/">Courtroom Interactive Demo</a> ·
  <a href="https://pypi.org/project/agent-courtroom/">PyPI</a> ·
  <a href="https://www.linkedin.com/in/vignesh-krishnan/">LinkedIn</a>
</p>

I design and ship **deterministic harnesses, guardrails, and production systems for AI agents**. Most AI demos stop at prompting; my work focuses on AST-level enforcement, crash-safe tool execution, multi-agent decision pipelines, and systems that verify themselves under real-world failure modes.

---

### Selected Work

| Project | What it is | Proof &amp; Links |
|---|---|---|
| [**Courtroom**](https://github.com/krishnanvignesh/courtroom) | Open-source anti-cheat harness &amp; AST-stripped blind testing for coding agents (Claude Code, Codex, Cursor, Antigravity, MCP, GitHub Action). | **20/20** recall · **0%** FP · **&lt;1.1 ms** pre-guard · [PyPI](https://pypi.org/project/agent-courtroom/) · [Live Demo](https://krishnanvignesh.github.io/courtroom/) · [Case Study](https://krishnanvignesh.github.io/work/courtroom/) |
| [**TradingAgents Live**](https://krishnanvignesh.github.io/work/trading-agents/) *(private)* | Multi-agent LangGraph NSE trading daemon on Zerodha Kite with a custom zero-dep visual node-graph strategy builder (`power-link`) and per-strategy capital silos. | **1,004+** tests · **+15.5%** 24-mo replay alpha (Varsity trend) · [Architecture Case Study](https://krishnanvignesh.github.io/work/trading-agents/) |
| [**AP Agent Harness**](https://github.com/krishnanvignesh/fourx-take-home) | Direct-SDK (`anthropic` / `openai`) accounts-payable CLI agent with live model switching, AES-256-GCM at-rest state, and `SIGINT`/`SIGKILL`-safe posting. | Zero framework bloat · fail-closed crypto · [Repo](https://github.com/krishnanvignesh/fourx-take-home) · [Case Study](https://krishnanvignesh.github.io/work/ap-agent-harness/) |
| [**OpenEnv RL Environments**](https://krishnanvignesh.github.io/work/openenv-environments/) | OpenEnv-compliant RL simulations: **Energy Grid Control Room** (micro-grid battery load balancer with 3 graded scenarios) &amp; [**Multi-Agent Task Manager**](https://github.com/krishnanvignesh/ScalerHackathon-AI-Manager). | Deterministic `0.0–1.0` graders · Dockerized OpenEnv · [Public Repo](https://github.com/krishnanvignesh/ScalerHackathon-AI-Manager) · [Case Study](https://krishnanvignesh.github.io/work/openenv-environments/) |
| [**Ox-ford Academy**](https://krishnanvignesh.github.io/work/oxford-academy/) *(private)* | Full-stack React + Express + PostgreSQL LMS &amp; CRM with 4-role RBAC, later re-architected and frozen to a `$0`/mo static edge architecture. | Multi-role RBAC + zero-cost static migration · [Case Study](https://krishnanvignesh.github.io/work/oxford-academy/) |

---

### Engineering Focus

- **Deterministic agent guardrails:** Enforcing invariants in ASTs, shell hooks, and blind tests instead of hoping system prompts hold under drift.
- **Provider-agnostic agent harnesses:** Canonical message logs, strict schema validation, human-in-the-loop pause/resume, and crash recovery.
- **Autonomous decision &amp; RL systems:** Multi-agent debate graphs, regime-aware rule engines, OpenEnv simulations, and replay backtesting with hard risk bounds.
- **Zero-waste architecture:** Pure stdlib where dependencies hurt, static compilation where servers aren't paying rent.

---

### Stack

| Area | Tools |
|---|---|
| **Languages** | Python 3.11+, TypeScript, SQL |
| **AI &amp; Agents** | MCP, Anthropic / OpenAI / Gemini SDKs, LangGraph, OpenEnv, deterministic AST &amp; hook guardrails |
| **Web &amp; Backend** | FastAPI, React, Vite, Express, PostgreSQL, SQLite, zero-build HTML/CSS/JS |
| **Infra &amp; Verification** | Docker, GitHub Actions, GitHub Pages, DigitalOcean, Cloudflare, pytest, Playwright |

---

### Connect

- **Website, Architecture Case Studies &amp; Notes:** [krishnanvignesh.github.io](https://krishnanvignesh.github.io/)
- **LinkedIn:** [linkedin.com/in/vignesh-krishnan](https://www.linkedin.com/in/vignesh-krishnan/)
- **Consulting &amp; Collaboration:** Available selectively for technical consulting and advisory on AI agent harnesses, deterministic guardrails, evals, and production agent architecture — reach out via [LinkedIn](https://www.linkedin.com/in/vignesh-krishnan/) or [krishnanvignesh.github.io/#collaborate](https://krishnanvignesh.github.io/#collaborate).
