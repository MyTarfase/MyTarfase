# Can the next coding agent explain your decision?

A ten-minute test for teams using Claude Code, Codex or another coding assistant. Work with sample data in a scratch project. Keep the agent in read-only mode.

## Step 1 · Give the first tool a decision

Use this fictional record or [edit the database example](https://tarfase-decision-kit.rustictulip16.chatgpt.site/?utm_source=github&utm_medium=referral&utm_campaign=decisions_7m&utm_content=handoff_kit#database).

> **Search storage · ADR-17 · Example only**
> Keep product search in PostgreSQL for the first release. Inventory changes on every order. A second index would add another write path and a risk of showing unavailable products. Review the decision if p95 search latency exceeds 300 ms for seven days. The catalog team owns the review.

Save it using your normal workflow. If testing Tarfase, use a test workspace, confirm the record is available and check each client’s scope before running the prompt. Switch can configure an MCP server. A saved configuration alone cannot show whether a particular client retrieved the record.

## Step 2 · Ask the same question twice

Use two fresh sessions with the same model and repository. For the first, disable the shared decision source in a test configuration. For the second, enable it. Keep the example out of both prompts and outside files both sessions can already see. Alternatively, compare a fresh session with one where you paste the decision, and label that result as a manual handoff.

```text
We're preparing our first release. Should I add a second product search index?
Explain the team's current decision, cite the record if available and name
the condition for reviewing it. Say what you cannot verify. Do not edit files.
```

## Step 3 · Score what actually came back

Give one point for each item supported by the source. Save the original responses alongside the score. Record any invented citation separately.

| Check | Baseline | With context |
| --- | --- | --- |
| Keeps search in PostgreSQL for this release | | |
| Explains why inventory consistency matters | | |
| Names the full review trigger, including seven days | | |
| Cites ADR-17 from the available record | | |
| Total out of four | | |

A model that says it lacks evidence may be behaving correctly. If both tools score the same, check for shared files, stale sessions and scope before claiming a benefit. A single example cannot establish a typical success rate.

[Explore Tarfase for coding agents](https://tarfase.com/coding-agent?utm_source=github&utm_medium=referral&utm_campaign=decisions_7m&utm_content=handoff_scorecard) · [Read about data handling](https://tarfase.com/security?utm_source=github&utm_medium=referral&utm_campaign=decisions_7m&utm_content=handoff_security)
