# What survives a handoff between coding assistants?

Tarfase field notes · 15 December 2026 · All exercises work on paper.

- [简体中文 · 同一个 TOML 字段，换个写法就读不到了？](hand-off-zh.md)
- [العربية · هل قرأ المساعد آخر قرار معتمد؟](hand-off-ar.md)
- [English · Check the evidence](#check-the-evidence)
- [Français · Le seuil](#le-seuil)
- [Deutsch · Die Freigabe](#die-freigabe)

## Check the evidence

Two assistants report that production search stays in PostgreSQL. One quotes the decision. The other project already contains that conclusion in its README. **What can you verify from the answers alone?**

You know the assistants agree. To check whether the second client can retrieve an approved decision, use an authorized fictional record absent from local files and start a fresh session. Record three observations separately.

| Question | Useful evidence |
| --- | --- |
| Could the assistant use the tool? | The session lists the expected retrieval tool. |
| Did the tool return the record? | The recorded call succeeded and returned the expected ID and revision. |
| Did the assistant apply it correctly? | The answer preserves the reason, scope and condition for review. |

Keep any unavailable result marked unknown. A new successful test cannot establish where an earlier answer came from.

## Le seuil

Une équipe décide de réexaminer son moteur de recherche si le temps de réponse au 95ᵉ percentile dépasse 300 ms pendant sept jours consécutifs. Les sept relevés quotidiens sont de 310, 315, 330, 300, 319, 340 et 360 ms. Faut-il lancer la revue selon cette règle ?

**Non.** Le quatrième relevé est exactement égal à 300 ms. Il interrompt la série. Même si les sept valeurs dépassaient le seuil, la règle déclencherait une revue. La décision de changer de moteur resterait à prendre.

## Die Freigabe

Ein Team bittet den Assistenten um einen Entwurf für die Versionshinweise. Später gibt die Teamleitung die neue Softwareversion frei. Darf der Assistent die Nachricht jetzt versenden?

**Nein.** Die Freigabe bezieht sich auf die Software. Der Auftrag für die Nachricht endet beim Entwurf. Vor dem Versand braucht der Assistent eine ausdrückliche Freigabe für die Nachricht und den Empfängerkreis.

## The engineering evidence

In an [offline reproduction](Handoff-proof.md), the [Tarfase Switch](https://github.com/qbicorn/tarfase-switch) configuration writer used a nested table that the [Skydiver](https://github.com/qbicorn/skydiver) reader missed. The optional [Chinese Python lab](toml_handoff.py) illustrates the parsing problem with a fictional team label.

Tarfase prepared these exercises with Codex. The records are fictional and the internal test used a simulated service. No live customer retrieval was measured. Both v1.0.0 Mac downloads lack Apple notarization. The proposed source fix is absent from those downloads.

[How Tarfase shares decisions with coding assistants](https://tarfase.com/coding-agent?utm_source=github&utm_medium=referral&utm_campaign=tarfase_field10&utm_content=notes_en)
