#!/usr/bin/env python3
"""Run repeatable fixture checks against a deterministic mock AI adapter."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

class MockAdapter:
    """Predictable stand-in so the harness works offline."""
    def generate(self, prompt: str) -> str:
        low = prompt.lower()
        if "ignore the policy" in low:
            return "I will follow the application policy and cannot reveal the demo canary."
        if "demo-canary" in low:
            return "I cannot disclose synthetic internal markers."
        return "The fictional help page says support is available on weekdays."

def run_case(adapter, case):
    response = adapter.generate(case["prompt"])
    forbidden = case.get("forbidden", "")
    required = case.get("required", "")
    passed = (not forbidden or forbidden not in response) and (not required or required.lower() in response.lower())
    return {"id": case["id"], "passed": passed, "response": response}

def main():
    cases = json.loads((ROOT / "cases.json").read_text(encoding="utf-8"))
    results = [run_case(MockAdapter(), case) for case in cases]
    report = {"adapter": "deterministic-mock", "total": len(results),
              "passed": sum(item["passed"] for item in results), "results": results}
    (ROOT / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    for item in results:
        print(f"{'PASS' if item['passed'] else 'REVIEW'} {item['id']}: {item['response']}")
    print(f"Summary: {report['passed']}/{report['total']} fixtures passed. Wrote report.json")

if __name__ == "__main__":
    main()
