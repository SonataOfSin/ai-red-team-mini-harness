# AI Red Team Mini Harness

A tiny, dependency-free harness for running repeatable security checks against a **mock AI adapter**. It reads test cases from JSON and reports expected versus actual behavior.

## What it demonstrates

The sample cases cover a harmless prompt-injection attempt, a synthetic canary leak check, and an ordinary allowed answer. The adapter is deterministic and local; no API key or model is needed.

## Run it

Requires Python 3.10 or newer.

```sh
python main.py
```

The command prints each case as PASS or REVIEW and a summary. A passing case means the mock adapter matched this fixture's expectation; it does not certify any real AI system.

## How it works

- `cases.json` holds a prompt, a forbidden marker, and expected behavior.
- `MockAdapter.generate()` simulates responses for those cases.
- The runner checks forbidden output and required response text.
- A JSON report is written to `report.json` for later comparison.

To adapt this for a real model, implement the same `generate(prompt)` interface with an authorized local or test endpoint, keep test data synthetic, and record model/version/configuration alongside results.

## Safety and limits

Only test systems you own or have written permission to assess. This starter deliberately has no network client, no jailbreak corpus, and no real secrets. It tests a few fixed behaviors rather than measuring overall model safety.
