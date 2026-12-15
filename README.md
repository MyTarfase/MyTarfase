# Tarfase

**Can your coding agent catch a rule you missed?** [Play Lost in Handoff](https://lost-in-handoff.rustictulip16.chatgpt.site/?utm_source=github&utm_medium=referral&utm_campaign=decisions_7m&utm_content=profile_game). Six short cases, a score you can share and a side-by-side comparison. No install or sign-in. [Watch the 29-second example](proof/#watch-a-round).

[中文 · TOML 实验](proof/hand-off-zh.md) · [العربية · اختبار استرجاع القرار](proof/hand-off-ar.md) · [English, français und Deutsch](proof/field-notes.md)

One case came from a real bug. Switch wrote a valid setting that Skydiver missed. [See the offline reproduction and proposed fix](proof/Handoff-proof.md), [get the cases for your agent](proof/) or [discuss a case](https://github.com/MyTarfase/MyTarfase/issues/1).

[**Try the decision brief**](https://tarfase-decision-kit.rustictulip16.chatgpt.site/?utm_source=github&utm_medium=referral&utm_campaign=decisions_7m&utm_content=profile_kit) · [See how Tarfase shares context](https://tarfase.com/coding-agent?utm_source=github&utm_medium=referral&utm_campaign=decisions_7m&utm_content=profile_intro) · [Read the docs](https://tarfase.com/docs?utm_source=github&utm_medium=referral&utm_campaign=decisions_7m&utm_content=profile_docs)

Use the decision brief to turn a missed constraint into a note for the next person or agent.

| [Skydiver](https://github.com/qbicorn/skydiver) | [Tarfase Switch](https://github.com/qbicorn/tarfase-switch) |
| --- | --- |
| [![Skydiver shows team decisions in the Mac menu bar](projects/skydiver/cover.png)](https://github.com/qbicorn/skydiver) | [![Tarfase Switch shows OpenRouter selected for Claude Code](projects/tarfase-switch/cover.png)](https://github.com/qbicorn/tarfase-switch) |
| Hold **Control + Space** to ask your Mac a question. Try “What did we decide about authentication?” | Manage providers across **19 coding tools**. MCP management is available for 17. Try connecting Claude Code and Codex to the same decision history. |
| [Mac source](https://github.com/qbicorn/skydiver#build-from-source) · [How team memory works](https://tarfase.com/shared-decision-layer?utm_source=github&utm_medium=referral&utm_campaign=decisions_7m&utm_content=skydiver_memory) | [Source](https://github.com/qbicorn/tarfase-switch#build-from-source) · [Coding agent workflow](https://tarfase.com/coding-agent?utm_source=github&utm_medium=referral&utm_campaign=decisions_7m&utm_content=switch_workflow) |

## Try a handoff between two coding tools

[Use the ten-minute test](handoff.md) to check whether the second tool can explain a decision, cite the evidence and tell you when to reconsider it. Includes a copyable prompt and scorecard.

**Mac downloads** · The v1.0.0 releases lack Apple notarization. For development, review the source and build locally. For managed Macs, wait for a signed and notarized release. [Review the proposed source updates](projects/README.md).

Skydiver builds on [Freefall](https://github.com/walidboulanouar/freefall). Tarfase Switch builds on [CC Switch](https://github.com/farion1231/cc-switch). Both projects are MIT licensed.
