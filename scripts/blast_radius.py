#!/usr/bin/env python3
"""Calculate blast radius of a code change from call graph + dependency data."""
import json, sys

def calculate(data):
    direct_callers = data.get("callers", [])
    dependents = data.get("dependents", [])
    files_changed = data.get("files_changed", [])
    
    blast = {
        "direct_impact": len(direct_callers),
        "transitive_impact": len(dependents),
        "files_at_risk": list(set(direct_callers + dependents)),
        "risk_level": "low",
    }
    total = blast["direct_impact"] + blast["transitive_impact"]
    if total > 20: blast["risk_level"] = "critical"
    elif total > 10: blast["risk_level"] = "high"
    elif total > 5: blast["risk_level"] = "medium"
    
    blast["recommendation"] = {
        "low": "Safe to proceed. Standard review.",
        "medium": "Notify code owners. Run full test suite.",
        "high": "Require senior review. Run integration tests.",
        "critical": "Architecture review needed. Consider phased rollout.",
    }[blast["risk_level"]]
    return blast

if __name__ == "__main__":
    print(json.dumps(calculate(json.loads(sys.argv[1])), indent=2))
