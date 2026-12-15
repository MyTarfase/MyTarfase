# Lost in Handoff

Six short engineering decisions for a person and a coding assistant. This is a Tarfase exercise with fictional records. One case draws on [a reproducible configuration problem](Handoff-proof.md) between two open-source projects.

[**Play in the browser**](https://lost-in-handoff.rustictulip16.chatgpt.site/?utm_source=github&utm_medium=referral&utm_campaign=decisions_7m&utm_content=proof) · [Case data](cases.json) · [Answer key](answers.json)

## Compare two answers

1. Try the cases yourself. Give a fresh chat only the case data. No workspace, private files or software installation is needed.
2. Ask for six letters in order and one short reason per case. Enter the letters on your results screen. The answer key is public, so treat this as a conversation starter.
3. Pick one mismatch. Which fact changed the answer? Which rule would need clarification in a real pull request?

[Discuss a case or suggest a correction](https://github.com/MyTarfase/MyTarfase/issues/1). Please share fictional examples only.

To check your actual workflow, try the [ten-minute handoff](../handoff.md). For the underlying tools, see [Skydiver](https://github.com/qbicorn/skydiver) and [Tarfase Switch](https://github.com/qbicorn/tarfase-switch). Their v1.0.0 Mac downloads lack Apple notarization. The proposed [patch](Skydiver-handoff.patch) changes Skydiver source only and is not included in that release.

[How Tarfase shares context](https://tarfase.com/coding-agent?utm_source=github&utm_medium=referral&utm_campaign=decisions_7m&utm_content=proof_readme)

## Watch a round

This walkthrough shows the answers to cases four and six. The demo deliberately picks one wrong answer. The comparison uses a single blind internal agent run with the original wording, before we clarified the time window and the retrieval question. The correct choices are unchanged. This is a demonstration of the interface, not a measure of how agents perform in general.

[![Two clients give the same answer. The demo checks whether either one actually retrieved the record, compares the choices and shows the nested settings bug.](handoff.gif)](https://lost-in-handoff.rustictulip16.chatgpt.site/?utm_source=github&utm_medium=referral&utm_campaign=decisions_7m&utm_content=proof_demo)
