# Code Search Examples

## Example 1: "Where do we handle payment retries?"
```
semantic_search(query: "payment retry exponential backoff")
→ [{file: "src/retry.rs", line: 23, snippet: "pub fn retry_with_backoff(...)"}]
```

## Example 2: "What calls the auth middleware?"
```
call_graph(symbol: "auth_middleware")
→ {callers: ["router.rs:15", "api/v1.rs:8", "api/v2.rs:12"]}
```

## Example 3: "Who owns the billing code?"
```
codeowners(paths: ["src/billing/"])
→ {owners: ["@billing-team", "@finance-eng"]}
```
