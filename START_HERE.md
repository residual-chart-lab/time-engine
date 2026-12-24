**[Waypoints 2 · Start here / ここから始める](RELEASE.md)**  |  [Before you choose / 選ぶ前に](CHOICE.md)

# Start using Time Engine

English · [日本語](#日本語)

**Try moving one boundary.** From the extracted folder run `python -I -B -X utf8 run_boundaries.py`. Look at the last two numbers in each row. [Choose your own cuts or return to a question in a notebook](WAYPOINTS.md).

Choose a first operation. To read the words behind a decision, use the included continuity runtime to [open the decision bookmark](research/continuity-preview-v001/README.md). To run the mathematical model, compare the retained, erased and restored histories in the [RR57 experiment](docs/RR57_EMBEDDED_THREE_FLOWER.md).

## Try the idea in a handoff

Two reports say a shelf is stocked. Scanner M71 is later found faulty. If both reports used M71, request a fresh count. If the second used a working scanner, M92, keep the count and cite M92. If the report only says “checked twice,” ask which scanner produced each reading. [Three lines to reuse and the Free Numbers example](FOR_AGENTS.md#a-free-numbers-pattern-you-can-use-in-plain-text)

## Run a cycle

Follow the [P0 startup guide](docs/P0_STARTUP.md) to start the engine, select a move and close one cycle. Save the checkpoint and its SHA-256. Resume it in a new process and advance through the second and third cycles to upper-cell certification. For the repository E2 interface, feed the commands in `examples/e2-three-flowers.jsonl` to the running process, one JSON object per line.

To keep original sources and your own readings for a later task, use the [open-use package](docs/OPEN_USE_2026_11.md).

---

## 日本語

**境界を一つ動かしてみる。** 展開した直下で `python -I -B -X utf8 run_boundaries.py` を実行します。各行の最後の二つの数に注目してください。[自分で切る位置を選ぶ・手帳の問いに戻る](WAYPOINTS.md#日本語)

TEの数理模型は、保存した履歴と未来の要求から、現在どの手が通るかを計算します。[三輪の標本](docs/RR57_EMBEDDED_THREE_FLOWER.md)では、保持・消去・復元で候補を比較できます。

入口札の二つの案からどちらを採ったか、引き継いだ人が確かめたいときに、提案と決定の原文を一枚のしおりから開けます。[継続プレビュー v0.2 の使い方](research/continuity-preview-v001/START_HERE_JA.md#案と決定を一緒に読み返す)

## 計算なしで使える自由数の型

**同じ答えが二つある。根拠を一つ外しても、答えはまだ同じ？**

たとえば、二つの引き継ぎに、どちらも「棚Pには在庫あり」と書いてある。後から「検査器M71の観測は無効」と分かった。次の一手は、原文の一箇所で分かれる。

| 原文に残っていること（架空例） | 次の一手 |
|---|---|
| 二件ともM71で確認した | 在庫は未確認に戻す。再計測を頼む。 |
| 一件はM71、もう一件は今も有効なM92で確認した | 「在庫あり」を維持する。根拠としてM92の観測を示す。 |
| 「二件確認」とだけあり、検査器名が分からない | 「M71以外の有効な観測はある？」と照会する。 |

引き継ぎには、次の三行をそのまま貼れる。根拠の欄には短い原文か、その記録を持つ相手に尋ねる一問を書けばよい。

```text
いまの答え　＿＿
この根拠 ＿＿ が使えなくなっても、同じ答えで進める？
残る根拠（または確かめたい一問） ＿＿ → 次の一手 ＿＿
```

自由数での手本も一行で読める。`i | i` と `j | j` はそのまま掛けるとどちらも −1。すき間に k を挟んでも両方 k。i を挟むと −i と +i に分かれる。仕事で借りるのは「次にする操作を一つ決めて、同じ答えのままかを確かめる」という部分だ。

## ほかの入口

- **文脈が途切れた仕事を続ける**　継続プレビュー v0.2 は、提案と決定の原文をまとめて読み返せます。配布ページに実行用ZIP、日本語の手引き、照合用SHA-256があります。[v0.2を入手する](https://github.com/residual-chart-lab/time-engine/releases/tag/continuity-preview-v0.2-2026-11-26)
- **自分の原文や判断を小さく保存する**：[open-use v0.1.1](docs/OPEN_USE_2026_11.md)。必要なときだけ使う任意の入口。
- **数理模型を動かす**：[P0の固定状況](docs/P0_ACCEPTED_STATUS.md)、または下記の従来E2手順。

プレビューの範囲と確認済み事項は各入口に記載しています。旧配布物は再現用に保持しています。

---

## 従来のE2起動手順（元の案内を保持）

# Time Engine — まず動かす

2026-10-24。配布前のE2操作系。対象は、監査済みE1の限定入口と、既存RR69の三輪模型。

1. [入口の固定状況](docs/ENTRY_TRANSPORT_E1_STATUS.md)で対応範囲を確認する。
2. [操作手順](docs/STEP_SESSION_E2.md)に従い `run_time_engine.py` を起動する。
3. `examples/e2-three-flowers.jsonl` の命令を標準入力に一行ずつ渡す。

入口は最初に一度認証し、同じプロセスで保持する。要求・選択・精査の後、`advance` 一回につき一輪を閉じる。第三輪の次の `advance` は上位セルを認証し、`STOPPED` になる。

第一輪以降の閉じた過去は巻き戻さない。停止や復旧には `save` と起動時の `--resume` を使う。既存の `README.md` は研究模型の索引として残している。

