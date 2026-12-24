# Before you choose ｜ 選ぶ前に

**The same 15 moves repeat. All 15 fixed views return to their starting values each round. What would you try next?**

Pause before opening the results. Name what caught your attention and what would change your choice. Replace the quoted text below with your own words. Choose a fresh folder and a public-safe alias. The exercise stores a synthetic prompt and your entries. It does not import chat history. Shell history may retain arguments.

**同じ15手を繰り返す。固定した15窓の値は毎周元に戻る。次に何を試す？**

結果を開く前に、目に留まったことと、何が分かれば選び直すかを自分の言葉で書いてください。引用符の中身は書き換えます。新しいフォルダと仮名を使ってください。練習問題と自分で入力した内容だけを保存します。コマンド履歴にも入力が残り得ます。

## 1 · Mark / 印を置く

Run one of the following. どちらか一つを実行します。

~~~sh
python -I -B -X utf8 choice.py ../my-room --actor Reader begin "My question and what would change my choice"
~~~

~~~sh
python -I -B -X utf8 choice.py ../my-room --actor Reader --ja begin "自分の問いと、選び直す条件"
~~~

## 2 · Return / 読み返す

Open [the findings](FINDINGS.md). Compare your question with what you noticed this time. When have you used this criterion before? Look for a counterexample too. Distinguish a recorded event from your later explanation. Unknown is fine.

[検算結果](FINDINGS.md)を開きます。最初の問いと、今気づいたことを比べてください。この基準を以前にも使った場面は？　使わなかった場面は？　当時の記録と今の解釈を分け、分からないことはそのままに。

~~~sh
python -I -B -X utf8 choice.py ../my-room --actor Reader return "My new reading / 新しい読み" "My next move / 次の一手"
~~~

The original and your reading appear together. To add another reading, append --id third. To revisit the second one later, use the command below. If you already saw the result, say so. For a retrospective mark on real sources use [waypoint.py](WAYPOINTS.md) with --retrospective.

最初の問いと追記が一緒に表示されます。さらに追記する場合は末尾に --id third を付けます。結果を先に知っていた場合はその旨を記してください。手帳を後から開くには次のコマンドを使います。

~~~sh
python -I -B -X utf8 waypoint.py --workspace ../my-room read --id second --radius 0
~~~
