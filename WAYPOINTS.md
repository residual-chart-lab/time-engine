**[Waypoints 2 · Start here / ここから始める](RELEASE.md)**  |  [Before you choose / 選ぶ前に](CHOICE.md)

# Where would you pause?

English · [日本語](#日本語)

Two people propose a sign. A third chooses the wording and says where to put it. Today you need the words. Tomorrow you may be the one hanging the sign.

**Choose a point to return to.** Keep the question you have now. When the job changes, you can open the same passage, notice a different detail and choose your next move. What you make of the interval is up to you.

## Try it in a notebook

Run these commands from the extracted folder with Python 3.12. Choose a fresh name for the fictional notebook. If you already made `demo-room` following [the release guide](RELEASE.md), start with the second command.

```sh
python -I -B -X utf8 research/continuity-preview-v001/make_demo.py --workspace demo-room
python -I -B -X utf8 waypoint.py --workspace demo-room mark --id sign --actor Reader --after s000025 --question "Which wording did they choose?" --retrospective
python -I -B -X utf8 waypoint.py --workspace demo-room read --id sign
```

The mark sits just after the receptionist’s proposal. The three originals show both proposals and the decision. The coordinator chose the receptionist’s words. Now read the last sentence again as the person installing the sign.

```sh
python -I -B -X utf8 waypoint.py --workspace demo-room reread --mark sign --id placement --actor Installer --source s000026 --reading "The coordinator specified a position too." --next "Place the sign just before the frosted glass."
python -I -B -X utf8 waypoint.py --workspace demo-room read --id placement --radius 0
```

You get the first question, both bound originals and the installer's reading. Each reading has its own author and time. Try a different question at the same point by giving the new note its own ID.

## Use it in your work

- **Mark.** In a [continuity notebook](research/continuity-preview-v001/README.md), choose a source ID returned by `capture`. Use `mark` at that moment, even when the source is the last one available. Add `--retrospective` when choosing a spot in hindsight. The demo takes this second route.
- **Reopen.** Run `python -I -B -X utf8 waypoint.py --workspace demo-room list` to find the eight most recent marks and readings. Set `--limit` for a different count. With `read`, choose `--radius` from 0 to 8. The default adds one neighboring source on each side in capture order. As the notebook grows, later words can come into view. Bound sources always appear.
- **Reread.** Use `--mark` with the original mark ID. Optionally repeat `--source` for up to seven more originals. Add `--next` when you have chosen a move. Each entry goes into TE as a separate reading. The active work and decision bookmarks keep their places.
- **Choose your role.** Use your own `--actor` and a fresh ID of up to 40 characters. `--role` accepts `main` (default), `shelf` or `user`. Use a trusted local notebook. The original text stays in its archive and the readings refer to it by ID and fingerprint.

## Move one boundary

```sh
python -I -B -X utf8 run_boundaries.py
```

Both paths start at −1, visit 1/9, −1/81 and 1/9, and return to −1. Both reach +1 in the upper check. Which came first, the earlier operation S or the newly built T?

The runner executes [RR62](docs/RR62_DEMAND_DIRECTED_RESIDUE.md) with retained history and x = −3/4. It reads each operation in the current context (`now`) and again in the context of the future requirement (`C`). It multiplies the responses within each block and compares the two lists using exact fractions.

| Two cuts | Current view | View C |
| --- | --- | --- |
| `H·H·ST` and `H·H·TS` | Same | Same |
| `HH·S·T` and `HH·T·S` | Same | Different |

Move the first cut past step three while keeping the second gap marked. S and T now occupy separate blocks. In C, the last two readings are approximately −23.6242 and +0.001084, in opposite orders. Try just the gap after step three.

```sh
python -I -B -X utf8 run_boundaries.py --view C --cuts 3 --json
```

Choose any increasing subset of 1, 2, 3 after `--cuts`. An empty set gives one whole block. `--json` returns exact values.

---

## 日本語

二人が入口札の文案を出した。三人目が文を選び、札を置く場所も決めた。今日のあなたは文面を確かめたい。明日はあなたが札を置く係かもしれない。

**どこへ戻れるようにしておくか、自分で選べる。** 今の問いをそこに置く。仕事が変わったら、同じ原文をもう一度開く。昨日は読み過ごした一言が、今日の一手を決めることがある。

### 手帳で試す

ZIPを展開した直下で Python 3.12 を使う。架空の手帳には新しい名前を選ぶ。[配布案内](RELEASE.md#日本語)で `demo-room` を作ったら、二行目から始める。

```sh
python -I -B -X utf8 research/continuity-preview-v001/make_demo.py --workspace demo-room
python -I -B -X utf8 waypoint.py --workspace demo-room mark --id sign --actor Reader --after s000025 --question "どちらの文案に決まった？" --retrospective
python -I -B -X utf8 waypoint.py --workspace demo-room read --id sign
```

印を置いたのは受付係が提案した直後。前後を開くと、舞台係の案、受付係の案、進行係の決定が並ぶ。採用されたのは受付係の文だ。今度は札を置く係として、進行係の言葉をもう一度読んでみよう。

```sh
python -I -B -X utf8 waypoint.py --workspace demo-room reread --mark sign --id placement --actor Installer --source s000026 --reading "進行係は置き場所も指定していた。" --next "すりガラスの手前に札を置く。"
python -I -B -X utf8 waypoint.py --workspace demo-room read --id placement --radius 0
```

最初の問い、結びつけた二つの原文、設置係の読みと次の一手が一緒に開く。誰がいつ読んだかもそれぞれに残る。別の読みが生まれたら、新しいIDで同じ印にもう一度戻れる。

### 自分の仕事で使う

- **印を置く。** [継続の手帳](research/continuity-preview-v001/START_HERE_JA.md)で `capture` が返した原文IDを選ぶ。その時点の最後の発言にも `mark` で問いを置ける。後から振り返って印を置くときは、上の例のように `--retrospective` を添える。
- **開く。** `python -I -B -X utf8 waypoint.py --workspace demo-room list` で最近の印と読みを新しい順に8件開く。件数は `--limit` で選べる。`read` の `--radius` は0〜8。初期値は収録順に前後一件ずつ。手帳に続きが入ると、印の先も読める。直接結びつけた原文はいつでも開く。
- **読みを重ねる。** `--mark` には最初の印のIDを指定する。`--source` で別の原文を最大七件まで追加できる。次の一手を選んだら `--next` に書ける。TEは一つひとつを独立した読みとして保存する。今の仕事と決定のしおりはそのまま残る。
- **役を選ぶ。** `--actor` には自分の名前、IDには40文字以内の新しい識別子を使う。`--role` は `main`（初期値）、`shelf`、`user` から選ぶ。手元の信頼できる手帳を使う。原文は手帳に置いたまま、IDと照合値で読みとつながる。

### 境界を一つ動かす

```sh
python -I -B -X utf8 run_boundaries.py
```

二本の経路は −1 を出発し、1/9、−1/81、1/9 を通って −1 に戻る。上位の認証値はともに ＋1。以前から持っていた手 S と、新しく作った手 T。どちらを先に使ったか。

[RR62](docs/RR62_DEMAND_DIRECTED_RESIDUE.md) の保持履歴、x = −3/4 で両方を実行する。各手の応答を現在の文脈（`now`）と未来要求の文脈（`C`）で読み、区間ごとに掛け合わせて有理数で照合する。

| 二か所で切る | 現在 | C から再読 |
| --- | --- | --- |
| `H·H·ST` と `H·H·TS` | 一致 | 一致 |
| `HH·S·T` と `HH·T·S` | 一致 | 差が出る |

第二手の後の印はそのままに、第一手の後の印を第三手の後へ移す。S と T が別々の区間に入る。C から読むと、最後の二つの値は約 −23.6242 と ＋0.001084。通った順に入れ替わる。では、第三手の後だけに印を置いたら？

```sh
python -I -B -X utf8 run_boundaries.py --view C --cuts 3 --json
```

`--cuts` の後に 1、2、3 から選んだ位置を昇順で並べる。空なら全体を一区間として読む。`--json` で正確な分数を受け取れる。
