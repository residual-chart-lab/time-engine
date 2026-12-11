# Specimen 06 · Two origins for action 7

English · [日本語](#日本語)

**Swap the first action on the same board and TE reaches the same endpoint with a different tool in stock for the next cycle.** Slots 7 and 8 are inventory positions. Read across a row to compare two runs with the same recipient state, context, inventory and target.

| First action on the branch that receives 7 | Response of the new 8 using 7 from branch 3 | Response of the new 8 using 7 from branch 0 |
|---|---:|---:|
| 3 | −0.102793748 | −0.320967284 |
| 0 | −0.100258842 | −0.313051643 |

Each value is the first component of action 8 evaluated in the recipient context. The other three components are zero. All four runs reached exactly (−1, 0, 0, 0) and published a level-three output. [Exact rational values and events](receipt.json)

In the original session, the player chose action 3, saw TE produce action 7, then asked to use that very action as the next head. The experimenter subsequently constructed the branch starting with 0 for this comparison. The ordinary inventory gate rejects the foreign 7 in both directions. For each cross-branch run the experimenter admitted only the certified donor action as the head of this request. The recipient then searched its own stock, produced action 8 and executed it under the standard rules. [Original moves and player’s words (Japanese)](../棋譜.md) · [Protocol](../protocol.md) · [Original receipts](../receipts.json) · [Fixed-head control](../control.json)

From the repository root, run the following command with Python 3.12. It replays the four runs and checks every field against the saved receipt.

```sh
python -B research/specimen-06/transfer/run_transfer.py
```

## 日本語

2026年12月11日。第六標本の事後対照。**同じ盤で先頭の7番を入れ替えると、同じ終点に着くために、TEが次に作る8番の働きが変わった。**

共通の七本から最初に3を選んだ枝と、0を選んだ枝を再現した。それぞれで生まれた7番を、両方の盤で先頭にした。表の各行では受け手の履歴、在庫八本、到着する接続文脈、指定終点を固定した。数値は一輪の途中でTEが作った8番をその文脈で実行した応答の第一成分。他の三成分はすべてゼロ。[有理数の実行票](receipt.json)

| 受け手の盤 | 3から生まれた7番を使う | 0から生まれた7番を使う |
|---|---:|---:|
| 3から始めた枝 | −0.102793748 | −0.320967284 |
| 0から始めた枝 | −0.100258842 | −0.313051643 |

標準の入口は別枝の7番を両方向とも拒否した。移植条件では、送り手で登録・認証されたその一本だけを受け手の先頭として通し、文脈到着前に標準の入口規則へ戻した。受け手の在庫に移植片は足していない。

四件ともTE自身が在庫を探索し、補正を作り、8番として登録・実行した。終点はすべて厳密に (−1,0,0,0)、出力はレベル3、在庫は八本から九本。各回の実行語を元のデコーダでも再生し、同じ一輪の記録を得た。受け手ごとに二本の8番を同じ文脈で評価し、応答の不一致を有理数で確かめた。

この試験で移植を指定したのは実験者。通常運転での自発的な移植や、持ち越した8番を次回採用するかは試験対象の外にある。

元の対局では、3を指したあと、出口で生まれた7番を次に使いたいと指し手が申し出た。0から始める枝と移植条件は、その後に実験者が組んだ。[発言順の棋譜](../棋譜.md)・[最初の実行票](../receipts.json)・[対照票](../control.json)

リポジトリのルートで上のコマンドを実行すると、四件の再計算と保存票の全項目照合まで進む。
