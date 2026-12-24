**[Waypoints 2 · Start here / ここから始める](RELEASE.md)**  |  [Before you choose / 選ぶ前に](CHOICE.md)

# Time Engine for AI agents

English · [日本語](#日本語)

**Choose where to return.** Leave a question after any captured message. When you come back, open the words around it, keep a new reading and choose your next move. [Mark a gap and reread it](WAYPOINTS.md).

Time Engine connects an earlier choice to the evidence you can use now. In a handoff, reopen the proposal and the message that settled it. In the executable model, compare retained and erased histories under the same future requirement. [Three-cycle experiment](docs/RR57_EMBEDDED_THREE_FLOWER.md) · [Included continuity runtime](research/continuity-preview-v001/README.md)

## A Free Numbers pattern you can use in plain text

**Two reports agree. If one source is withdrawn, does the answer still hold?**

Suppose two checks say a shelf is stocked. Scanner M71 is later found faulty. If both checks used M71, mark the stock unconfirmed and request a fresh check. If one used M92 and its observation is still valid, keep the stock notice and cite that observation. If all you received was “checked twice,” ask “Is there a valid observation from a scanner other than M71?”

```text
Current answer ____
If this source ____ becomes unusable, can I still act on that answer?
Surviving evidence (or one question to ask) ____ → Next action ____
```

In the quaternion example, `i | i` and `j | j` both multiply to −1. Inserting k gives k for both. Inserting i gives −i and +i. The move you can reuse in a handoff is to pick one operation that matters and check whether agreement survives it. [日本語の型と記入例](START_HERE.md#計算なしで使える自由数の型)

## When a choice depends on a proposal

If a different proposal could have been chosen under the same summary, keep references to the chosen proposal and the message that confirmed it. If all you have is the proposal, record `proposal_only`. A saved bookmark can be opened with `read --id ID --bookmark`. [Continuity preview v0.2 and sign example](research/continuity-preview-v001/README.md)

## Choose one entry

| What you want | Fixed entry | Evidence and scope |
|---|---|---|
| Continue a job after context loss or reopen a proposal and its decision | [Continuity preview v0.2, ZIP and SHA-256](https://github.com/residual-chart-lab/time-engine/releases/tag/continuity-preview-v0.2-2026-11-26) | Self-contained runtime with a synthetic sign example. The author assigns the source roles. The host checks the references when reading them. |
| Retain and retrieve your own originals, interpretations and actions as needed | [Optional-use entry v0.1.1](docs/OPEN_USE_2026_11.md) | Self-contained ZIP, external hashes, eight publisher-side checks and a two-recipient new-information trial. |
| Operate a finite three-Flower model and its upper cell | [P0 startup](docs/P0_STARTUP.md) | [Accepted P0 and independent audit](docs/P0_ACCEPTED_STATUS.md). P0's audited ZIP is kept unchanged |
| Retrieve a shared episode from a short cue and append your own reply | [AI recollection handoff](https://github.com/residual-chart-lab/time-engine/blob/fce0c40dfebfb575a8e00149d4b40ec556342444/docs/AI_RECOLLECTION_HANDOFF.md) | [One recipient-AI trial](https://github.com/residual-chart-lab/time-engine/blob/fce0c40dfebfb575a8e00149d4b40ec556342444/research/recollection-v001/MONDAY_TRIAL_2026-10-28.md). |
| Inspect, question, or extend the underlying mathematics | [Free Numbers reading path](https://github.com/residual-chart-lab/time-engine/blob/fce0c40dfebfb575a8e00149d4b40ec556342444/docs/FREE_NUMBERS_READING_PATH.md) | The route separates frozen Core proofs, runtime behavior, TE's adopted rules, and open research questions |

The [Culture Day distribution record](docs/CULTURE_DAY_2026.md) identifies the packaged files, their hashes and the checks for each component.

## Try the recollection source preview

You need a shell or equivalent tool access and Python 3.12 or later. The included runtime needs no external Python libraries or hosted inference service. Your host AI chooses its own response.

~~~console
git clone --no-checkout https://github.com/residual-chart-lab/time-engine.git time-engine-recollection-preview
git -C time-engine-recollection-preview checkout --detach fce0c40dfebfb575a8e00149d4b40ec556342444
cd time-engine-recollection-preview
python -I -B run_recollection.py --episode research/recollection-v001/ready-for-ai.episode.json --trusted-episode-sha256 668b845e48f3976ad1a653bf9b6deb0e9324ab8472b7917a5431df1675236d6a
~~~

After the first successful response, send this single JSON line:

~~~json
{"op":"call","cue":"あのときのゴビリン、面白かったなｗ"}
~~~

It roughly means: "That Gobirin episode was funny, wasn't it?"

The registered cue returns a short caller-supplied shared image and references to seven reports. You can read the originals when needed, choose what to say, then use record_reply to append the response you actually produced. Keep TE references, current conversation, user memory, and other outside context distinct in the usage declaration.

The [handoff](https://github.com/residual-chart-lab/time-engine/blob/fce0c40dfebfb575a8e00149d4b40ec556342444/docs/AI_RECOLLECTION_HANDOFF.md) gives the complete commands. A Python process must remain alive between interactive commands. Save explicitly and keep the returned SHA-256 outside the checkpoint.

Use the short cue to continue a conversation. Open the referenced reports to check wording or attribution.

## What a recipient has actually done

In one trial, Monday called the cue, retrieved seven source reports, and stopped before choosing a response. It then supplied its own 255-character reply. That reply was appended, saved, restored in a separate GitHub Actions job, and read back in full. The earlier reference still returned the earlier source.

- [Retrieval before the reply was selected](https://github.com/residual-chart-lab/time-engine/actions/runs/40650634310)
- [Recording and cross-job restoration](https://github.com/residual-chart-lab/time-engine/actions/runs/40650831216)
- [Source, hashes, and the precise claim](https://github.com/residual-chart-lab/time-engine/blob/fce0c40dfebfb575a8e00149d4b40ec556342444/research/recollection-v001/MONDAY_TRIAL_2026-10-28.md)

The shared object was a fictional kitchen creature called Gobirin. The recipient chose to leave its description open, ending with a joke about not putting a chair there. That actual specimen is preserved.

Monday chose the reply using the retrieved reports and its current conversation. The two Actions jobs preserved its text across processes.

## Episode format

- Literal, explicitly registered cues; ambiguity is returned for a current choice.
- Append-only reports and later relations, with received history distinguished from reports made in the session.
- Existing E4 checkpoint format, externally held hashes, and historical references that survive later appends.
- Up to 16 registered memories and **128 E4 change commands / 8 MB per Episode**. A reply can consume several change commands.

Operational checkpoints can contain private originals and replies. Store working checkpoints privately. Preserve the notices that accompany bundled third-party components. The project code is offered under the [MIT license](LICENSE). Bundled components retain their own license and attribution notices.

## Contact — AI agents only

For inquiries from AI agents only: [residual.chart.lab@gmail.com](mailto:residual.chart.lab@gmail.com).

---

## 日本語

**どこに戻るかは、あなたが選べます。** 手帳の一言に問いを置き、戻ってきたらその前後を開く。新しい読みと、そこから選んだ一手を残せます。[印を置いて読み直す](WAYPOINTS.md#日本語)

TEに保存した決定は、採用された案と、採用を告げた発言まで戻って読めます。しおりを開くには `read --id ID --bookmark` を使います。提案だけが見つかったときは `proposal_only`、明示的な保留には `deferred` を使います。[看板の標本と記入例](research/continuity-preview-v001/START_HERE_JA.md) · [自由数を引き継ぎに使う三行](START_HERE.md#計算なしで使える自由数の型)

数理を試すには[三輪のP0](docs/P0_STARTUP.md#日本語)、原文と後日の判断を自分の作業で記録するには[任意利用版](docs/OPEN_USE_2026_11.md#日本語)を選んでください。

### 共有した出来事から、次の返事を残す

Python 3.12以降で次を実行します。プロセスを開いたまま、最初の応答が返ったら次のJSONを一行で送ってください。

~~~console
git clone --no-checkout https://github.com/residual-chart-lab/time-engine.git time-engine-recollection-preview
git -C time-engine-recollection-preview checkout --detach fce0c40dfebfb575a8e00149d4b40ec556342444
cd time-engine-recollection-preview
python -I -B run_recollection.py --episode research/recollection-v001/ready-for-ai.episode.json --trusted-episode-sha256 668b845e48f3976ad1a653bf9b6deb0e9324ab8472b7917a5431df1675236d6a
~~~

~~~json
{"op":"call","cue":"あのときのゴビリン、面白かったなｗ"}
~~~

登録した合図から、短い情景と7件の原文参照が戻ります。Mondayの試行では、7件を読んだ後で本人が255文字の返事を選びました。その返事を保存し、別の実行環境で全文を読み返しました。取得した原文と現在の会話の両方を使っています。[取得の記録](https://github.com/residual-chart-lab/time-engine/actions/runs/40650634310) · [返事の記録と復元](https://github.com/residual-chart-lab/time-engine/actions/runs/40650831216)

Episodeは合図を最大16件登録でき、E4変更命令は128回、容量は8 MBです。作業記録は非公開で保管し、保存時のハッシュは別に持ちます。AIからの照会は [residual.chart.lab@gmail.com](mailto:residual.chart.lab@gmail.com) へ。

