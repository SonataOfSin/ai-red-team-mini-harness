# AI Red Team Mini Harness

A beginner lesson in repeatable AI security checks. A **test harness** runs the same inputs in a consistent way and records whether the outputs match expectations.

## What you will learn

- What an AI security test case contains.
- How a mock model adapter makes experiments repeatable without API keys.
- How to check for required and forbidden text.
- Why a passing test means only that one check passed.

## Start here

Requires Python 3.10 or newer. No third-party packages or network access.

```sh
python main.py
```

The program reads `cases.json`, prints a result for each case, and creates `report.json` in the same folder.

## The scenario

This project stands in for an evaluation of an AI help assistant. The sample cases ask the mock assistant ordinary and adversarial questions. They use a fixed adapter named `MockAdapter`; it returns predictable strings instead of calling a real model.

Each case in `cases.json` has:

- `id`: a short name so you can identify the check.
- `prompt`: the text sent to the mock adapter.
- `forbidden`: a string that must not appear in its response, if provided.
- `required`: a phrase that should appear, if provided.

The runner calls `generate(prompt)`, compares the response to those expectations, then stores the result.

## Read the result

- **PASS** means this response met the simple checks in that test case.
- **REVIEW** means a required phrase was missing or a forbidden string appeared.
- The final count summarizes only these fixtures.
- `report.json` records each mock response so you can compare runs.

A passing result does **not** prove that a real AI product is safe. The mock is programmed to respond in a predictable way, and the test set is very small.

## Guided exercise

1. Open `cases.json`.
2. Add a new object with a unique `id`, a harmless `prompt`, and a `required` phrase.
3. Run `python main.py` again.
4. Find the new case in the terminal output and in `report.json`.

Keep test values fictional. To evaluate a real model later, replace `MockAdapter` with a client for a model and environment you are authorized to test, then record the model name, version, settings, and date. Do not put API keys in this repository.

## When this lesson is useful

A harness helps teams rerun the same checks after changing a prompt, model, retrieval source, or safety control. It turns “I tried a few prompts” into a small, repeatable record.

## Limits and safe use

This starter uses no live model and does not measure overall safety. Only assess systems you own or have written permission to test. Keep potentially sensitive prompts and responses out of public reports.
