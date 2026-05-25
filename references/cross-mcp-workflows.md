# Code Search Cross-MCP Workflows

## Code Search + GitHub: Find → Fix → PR
```
CODE: semantic_search(query: "payment retry") → {file: "src/retry.rs", line: 23}
CODE: call_graph(symbol: "retry_payment") → {callers: ["checkout.rs:12"]}
CODE: codeowners(paths: ["src/retry.rs"]) → {owners: ["@payments-team"]}
GITHUB: create_branch(branch: "fix/payment-retry")
GITHUB: create_pull_request(title: "fix: payment retry logic", body: "Fixes retry in src/retry.rs:23")
```

## Code Search + Jira: Impact Analysis
```
CODE: dependency_graph(module: "auth") → {dependents: ["api", "admin", "mobile"]}
CODE: find_references(symbol: "AuthMiddleware") → 15 usages
JIRA: create_issue(summary: "refactor: AuthMiddleware change impacts 15 files across 3 modules")
```
