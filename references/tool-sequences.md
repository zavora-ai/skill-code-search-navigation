# Code Search Tool Sequences

## Tools (8)
| Tool | Purpose |
|------|---------|
| `semantic_search` | Natural language code search |
| `lookup_symbol` | Find definition by name |
| `find_references` | All usages of a symbol |
| `call_graph` | Who calls this / what does this call |
| `dependency_graph` | Module dependencies |
| `codeowners` | Who owns this code |
| `context_pack` | Bundle all relevant files for a task |
| `explain_symbol` | AI explanation of a symbol |

## Sequence: Understand Before Changing (3 calls)
```
1. lookup_symbol(name: "PaymentHandler") → {file: "src/payments.rs", line: 45}
2. call_graph(symbol: "PaymentHandler") → {callers: ["checkout.rs:12", "retry.rs:30"]}
3. codeowners(paths: ["src/payments.rs"]) → {owners: ["@payments-team"]}
→ Now you know: what it is, who uses it, who to notify
```

## Sequence: Build Context for Implementation (1-2 calls)
```
1. context_pack(query: "implement payment retry with exponential backoff")
   → {files: ["src/payments.rs", "src/retry.rs", "src/config.rs"], total_lines: 450}
2. [Optional] explain_symbol(symbol: "RetryPolicy") → plain English explanation
```
