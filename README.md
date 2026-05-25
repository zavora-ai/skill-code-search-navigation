# Code Search & Navigation Skill

> Code intelligence for AI agents — semantic search, symbol lookup, call graphs, dependency mapping, blast radius analysis, and ownership resolution via mcp-code-search.

[![Skill Standard](https://img.shields.io/badge/standard-agentskills.io-blue)](https://agentskills.io)
[![MCP Server](https://img.shields.io/badge/mcp--server-mcp--code--search-green)](https://github.com/zavora-ai/mcp-code-search)
[![ADK-Rust Enterprise](https://img.shields.io/badge/ADK--Rust-Enterprise-purple.svg)](https://enterprise.adk-rust.com)
[![License](https://img.shields.io/badge/license-Apache--2.0-orange)](LICENSE)

## What This Skill Does

| Workflow | Tool Calls | What It Achieves |
|----------|-----------|------------------|
| Find Code | 1 | Semantic search across repos |
| Understand Symbol | 2-3 | Definition + call graph + owners |
| Blast Radius | 2-3 | Impact analysis before changes |
| Build Context | 1 | All files needed for a task |

### Without this skill:
- Grep-based search misses semantic matches
- No understanding of who calls what
- Changes made without knowing blast radius
- Reviews sent to wrong people (no ownership data)

### With this skill:
- Natural language code search ("payment retry logic")
- Full call graph tracing (callers + callees)
- Blast radius calculated before any change
- Code owners identified for proper review routing

## Installation

```bash
git clone https://github.com/zavora-ai/skill-code-search-navigation.git \
  ~/.skills/skills/code-search-navigation
```

## Requirements

**Required:** `mcp-code-search` (8 tools)

**Cross-MCP:**
- `mcp-github` — find code → create PR
- `mcp-jira` — impact analysis → create issue

## Folder Structure

```
code-search-navigation/
├── SKILL.md                       # Decision tree + workflows
├── scripts/
│   └── blast_radius.py            # Impact calculator from call graph data
├── references/
│   ├── tool-sequences.md          # 8 tools
│   ├── cross-mcp-workflows.md     # Code Search + GitHub + Jira
│   └── examples.md                # Find, understand, blast radius
├── README.md
└── LICENSE
```

## Example

**User:** "Where do we handle payment retries?"

**Result:**
```
Found: src/retry.rs:23 — pub fn retry_with_backoff(...)
Callers: checkout.rs:12, webhook.rs:30
Owner: @payments-team
```

## Scripts

### `blast_radius.py`
```bash
python scripts/blast_radius.py '{"callers": ["a.rs", "b.rs"], "dependents": ["mod_x", "mod_y"]}'
# → {"risk_level": "medium", "recommendation": "Notify code owners. Run full test suite."}
```

## Success Criteria

| Metric | Target |
|--------|--------|
| Trigger rate | 90% on code navigation queries |
| Context quality | Always include file path + line numbers |
| Blast radius | Calculated before recommending changes |

## Contributors

| [<img src="https://github.com/jkmaina.png" width="80px;"/><br /><sub><b>James Karanja Maina</b></sub>](https://github.com/jkmaina) |
|:---:|

## License

Apache-2.0 — Part of [ADK-Rust Enterprise](https://enterprise.adk-rust.com). Built with ❤️ by [Zavora AI](https://zavora.ai)
