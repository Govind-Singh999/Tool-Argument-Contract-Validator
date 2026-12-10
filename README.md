# Tool Argument Contract Validator

**GOVIND AI LABS — Govind Singh Kushwah**

Validate fictional tool-call arguments against a strict flat contract with required fields, primitive types and optional enums.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Scope and Limitations

Fictional data only. A custom flat contract subset, not a complete JSON Schema implementation, authorization check or execution engine. Rejects unknown arguments.

## Research Context and Attribution

- [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) — previously reported license metadata: MIT; research reference only.
- [interviewflowai/interviewflowai-mcp](https://github.com/interviewflowai/interviewflowai-mcp) — previously reported license metadata: MIT; research reference only.

Independently written with AI assistance; no upstream code, models, data or assets copied or bundled. Original upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

## Verification

9 local tests passed, including CLI valid and malformed input tests. See TEST_REPORT.txt. GitHub CI configured, not remotely verified.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
