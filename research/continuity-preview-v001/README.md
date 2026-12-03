# Time Engine continuity preview v0.2

English · [日本語の実行手順](START_HERE_JA.md)

When a handoff says “we chose the wording,” the next reader may need to know whose proposal was chosen and who confirmed it. A decision bookmark binds those roles to the archived messages. It can also record that the team explicitly deferred the choice, or that the writer has only found a proposal.

Use Python 3.12+ and a local writable folder. In the self-contained package, try the sign example:

```console
python -I -B -X utf8 make_demo.py --workspace demo-room
python -I -B -X utf8 continuity.py --workspace demo-room read --id demo-outcome --bookmark
```

The returned `sources.proposal.text` and `sources.decision.text` are the actual archived messages, with IDs and fingerprints. The person or agent writing the bookmark chooses the roles. A normal `resume` carries the references in its record budget. Open them when the exact wording or decision matters. To open a v0.1 room with the new host, keep its original backend at the path recorded in the room's configuration. See the [authoring example in Japanese](START_HERE_JA.md#案と決定を一緒に読み返す).

The repository source slice uses the historical directory name `continuity-preview-v001`. To run it directly, place the verified open-use v0.1.1 package contents in `open_use/` beside these files. From the repository root, `python tools/build_continuity_preview.py --base-zip <v0.1-continuity-zip> --out-dir <output-folder>` assembles the v0.2 ZIP from the pinned previous package and current source. [Previous self-contained package](https://github.com/residual-chart-lab/time-engine/releases/tag/continuity-preview-v0.1-2026-11-19) · [Component fingerprints](ORIGINS.json) · [Audit scope](AUDIT_SCOPE.md)

## Write a decision bookmark

Save this record as `sign.json` in the sign example and pass it to `note --file sign.json`. In your own workspace, use the IDs returned by `capture`.

```json
{
  "id": "sign-choice", "kind": "reading", "actor": "recorder", "actor_role": "main",
  "reading_time": "current", "slot": "sign", "adoption": "adopt",
  "payload": {"reading": "入口札の文面が決まった"},
  "sources": ["s000025", "s000026"],
  "decision_bookmark": {"state": "adopted", "proposal": "s000025", "decision": "s000026"}
}
```

Use `adopted` to link the proposal and decision. For `deferred`, cite the message that explicitly deferred the decision and include the proposal if available. For `proposal_only`, cite the proposal. Include every cited ID in `sources`. A later decision can occupy the same slot under a new ID. The earlier record keeps its own ID.

## Capture and resume your own work

```console
python -I -B -X utf8 continuity.py --workspace my-room init --backend open_use/te_use.py --work "my ongoing work"
python -I -B -X utf8 continuity.py --workspace my-room capture --session my-session.jsonl --start-marker "my capture boundary"
python -I -B -X utf8 continuity.py --workspace my-room resume
```

Capture reads user text and final answers from the specified supported session file. Use `BOOTSTRAP.json` and `RESUME.json` for the handoff. Reopen a source by ID for an exact quotation.

## Verify the example

Run `python -I -B -X utf8 test_continuity.py` for the 20 host checks and `python -I -B -X utf8 test_trial_evidence.py` for the 22 trial-evidence checks. Keep working data private and store its checkpoint hash separately from the distribution checksum.
