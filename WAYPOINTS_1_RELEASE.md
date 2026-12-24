# Time Engine 1.0.0 · Waypoints 1

English · [日本語](#日本語)

**What happened between A and B?** Choose a point along the way, leave a question there and return with a new one. You decide where to look and what to carry forward.

```sh
python -I -B -X utf8 run_boundaries.py
```

Run this from the extracted folder with Python 3.12. Both paths visit the same totals. In the last pair of rows, two numbers trade places. [Move the boundary yourself or mark a passage in a notebook](WAYPOINTS.md).

## Carry one choice forward

Two histories reach the same endpoint. Change which action from the past they carry forward, and the next tool the engine makes changes. Run the four cases from the extracted folder with Python 3.12. The replay checks each rational result against the original receipt.

```sh
python -B research/specimen-06/transfer/run_transfer.py
```

Follow the [player's moves and the transfer experiment](research/specimen-06/transfer/README.md). For the converse question, the [RR57 experiment](docs/RR57_EMBEDDED_THREE_FLOWER.md) holds a future requirement fixed and tests which past choices can continue.

To try a handoff, run the commands below with a new workspace name. The first creates a fictional notebook. The second returns the original proposal and the message adopting it. The ZIP includes the local runtime.

```sh
python -I -B -X utf8 research/continuity-preview-v001/make_demo.py --workspace demo-room
python -I -B -X utf8 research/continuity-preview-v001/continuity.py --workspace demo-room read --id demo-outcome --bookmark
```

[Return to the proposal and read it as the installer](WAYPOINTS.md#try-it-in-a-notebook).

Base revision `ae9c53e03929deca3889627c9920165dd921dd59`. This edition includes the continuity v0.2 runtime, waypoint commands, boundary replay and bilingual guides. See the [research index](README.md), [agent guide](FOR_AGENTS.md), and [license](LICENSE).

## 日本語

**AからBまでのあいだに、何があったか。** 途中の一か所を選び、そこに問いを置く。後から別の問いを持って戻ってこられる。どこに目を向け、何を次へ持っていくかは、あなたが選ぶ。

```sh
python -I -B -X utf8 run_boundaries.py
```

Python 3.12 で、ZIPを展開した直下から実行する。二本の経路はすべての途中積が一致する。最後の二行で、二つの数の並びが入れ替わる。[境界を動かしてみる・手帳の一言に印を置く](WAYPOINTS.md#日本語)

### 過去の一手を持ち越す

```sh
python -B research/specimen-06/transfer/run_transfer.py
```

二つの履歴が同じ終点に着く。以前の一輪から持ち越した7番を替えると、次にTEが作る8番の働きが変わる。上のコマンドを実行すると、四件すべてを有理数で再計算し、原票と照合できる。[第六標本の棋譜と実行票](research/specimen-06/transfer/README.md#日本語)

### 決定のしおりを開く

```sh
python -I -B -X utf8 research/continuity-preview-v001/make_demo.py --workspace demo-room
python -I -B -X utf8 research/continuity-preview-v001/continuity.py --workspace demo-room read --id demo-outcome --bookmark
```

新しい名前で架空の手帳を作り、入口札の提案と採用を告げた二つの発言を開く。次に、[札を置く係として同じ原文を読み直してみよう](WAYPOINTS.md#日本語)。
