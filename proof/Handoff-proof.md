# Why a Codex-only handoff can lose a team decision

**15 December 2026 · Offline reproduction · Proposed source patch**

Skydiver could read a Tarfase authorization header written inline. It missed the identical value when Tarfase Switch wrote it in a nested Codex table. In an isolated test, the unmodified reader reported `no-key`. With [this correction](Skydiver-handoff.patch), the same input produced `ready` and the answer below from a simulated decision service.

> **Question** — What did we decide about catalog search?
> **Answer** — Your team decided: Keep catalog search in PostgreSQL, because an extra write path risks stale inventory.

The transcript is a synthetic example. These results concern configuration parsing and the local answer path. They do not establish that the released apps can authenticate, retrieve live workspace data, capture speech or speak an answer. No customer data, real account, external request or live desktop session was used.

## Reproduction

1. Ran Switch’s [TypeScript preset](https://github.com/qbicorn/tarfase-switch/blob/062bbcf106e236fb605f3c2a78e73bff6c3d3971/src/lib/tarfase.ts#L49-L69) with a synthetic value. The preset enables Claude Code and Codex by default.
2. Compiled its isolated [transport selection](https://github.com/qbicorn/tarfase-switch/blob/062bbcf106e236fb605f3c2a78e73bff6c3d3971/src-tauri/src/mcp/validation.rs#L59-L70), [TOML writer](https://github.com/qbicorn/tarfase-switch/blob/062bbcf106e236fb605f3c2a78e73bff6c3d3971/src-tauri/src/mcp/codex.rs#L671-L690) and [table insertion](https://github.com/qbicorn/tarfase-switch/blob/062bbcf106e236fb605f3c2a78e73bff6c3d3971/src-tauri/src/mcp/codex.rs#L292-L315) functions with `toml_edit 0.22.27`. The output included a separate `[mcp_servers.tarfase.http_headers]` table.
3. Put that output in a temporary home with only a Codex configuration and no environment credential. The [Skydiver reader](https://github.com/qbicorn/skydiver/blob/d0925500303fc6ab09bc233d2fbd06f8d44f53cf/src/skydiver/memory/tarfase.py#L136-L164) stops at the next TOML table. A Claude Code, Cursor or direct app credential can mask the mismatch because these are checked first.
4. Replaced the section search with the Python standard TOML parser. It reads only the named Tarfase server’s HTTP authorization field, ignores comments and unrelated settings, and returns no credential on malformed or missing input. The [project requires Python 3.11 or newer](https://github.com/qbicorn/skydiver/blob/d0925500303fc6ab09bc233d2fbd06f8d44f53cf/pyproject.toml).

## Tests

| Python 3.12 memory tests | Passed | Failed |
| --- | ---: | ---: |
| Original suite | 10 | 0 |
| New tests added before source change | 10 | 2 |
| New tests and corrected source | 12 | 0 |

The two new tests exercise nested headers, lower-case authorization, comments, unrelated fields and servers, malformed types and syntax, and the disabled and explicit-key modes. The existing inline test remains in place. A second check on macOS ran the combined [source updates](../projects/README.md) with Python 3.15.2. The full Python suite passed 575 tests with 13 skipped. This check covers Python code only. Windows behavior, the signed Mac application and live retrieval still require separate verification.

## Run locally

Use a clean Skydiver checkout at `d0925500303fc6ab09bc233d2fbd06f8d44f53cf`. Save the patch in the parent directory. With a Python 3.11+ environment containing pytest, run these commands from the checkout.

```sh
git apply --check ../Skydiver-handoff.patch
git apply ../Skydiver-handoff.patch
PYTHONPATH=src python3 -m pytest tests/test_memory.py
```

For the independent offline replay, run the following Python block from the same directory with `python3 -IB`. The same block works on the original source for comparison. It creates a temporary home, clears environment values during the test and substitutes a local response for the online service.

```python
import asyncio
import os
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

sys.path.insert(0, str(Path("src").resolve()))
from skydiver.memory import intents
from skydiver.memory.tarfase import TarfaseMemory

synthetic = "tfk_" + "synthetic" * 3

async def fixture(url, key):
    assert key == synthetic
    return {"team_decisions": [{
        "title": "Keep catalog search in PostgreSQL",
        "rationale": "An extra write path risks stale inventory.",
    }]}

with TemporaryDirectory() as folder:
    home = Path(folder)
    (home / ".codex").mkdir()
    (home / ".codex/config.toml").write_text(
        '[mcp_servers]\n\n[mcp_servers.tarfase]\n'
        'url = "https://mcp.tarfase.com/mcp"\n\n'
        '[mcp_servers.tarfase.http_headers]\n'
        f'Authorization = "Bearer {synthetic}"\n',
        encoding="utf-8",
    )
    with patch.dict(os.environ, {"HOME": folder, "USERPROFILE": folder}, clear=True):
        memory = TarfaseMemory(mode="auto", fetcher=fixture)
        question = intents.match("What did we decide about catalog search?")
        answer = asyncio.run(intents.answer(question, memory, intents.Notes(home / "notes")))
        print(memory.status, answer)
```

**Release check.** Before describing a live handoff, test the packaged app in a disposable, approved workspace with only the intended connector enabled. Check a known decision against its source and verify that an unrelated workspace does not return it. Keep logs and screenshots free of credentials.
