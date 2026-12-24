# What changed between two readings? ｜ 二度の読みの間で変わったもの

[Return to your question / 最初の問いへ](CHOICE.md) · [Verification notes in Japanese / 証明と検算](PROOF_JA.md)

## 1 · A clock with five rounds / 五周で戻る時計

The Honey reading model proposes a letter before each move. We added one rule. Read the arriving phase only if the new front matches that letter. The proposal then depends on what was read. No round number is supplied.

蜜の候補を回す直前に取り、次の正面と一致したときだけ位相を読む規則を試しました。読み手に周番号は渡しません。

~~~
B2 B0 | D1 D0 | B0 | D2 D0 | A1 A0 | D0 | A2 A0 | B1 B0 | A0
~~~

| Round / 周 | Read positions / 読んだ手 | h | Candidate / 候補 |
|---|---|---|---|
| 1 | 1,13 | 0 → 7 | B → D |
| 2 | 8,10,11 | 7 → 5 | D → D |
| 3 | 8 | 5 → 4 | D → C |
| 4 | 3,5,6 | 4 → 2 | C → C |
| 5 | 3,13,15 | 2 → 0 | C → B |

Look at rounds 2 and 3. Both start at D and first read A on move 8. Only one reads D on move 10. What would you have missed if you had saved just the letter D?

2周目と3周目は同じDから始まり、最初に読むのも同じ8手目のA。それでも10手目のDを拾うのは片方だけ。Dという答えだけを保存したら、何を見落とすでしょう。

Every fixed nonempty subset of the four letters returns to zero each round. Even choosing any fixed schedule of the 15 positions gives only eventual periods 1 or 3. The new rule admits periods 1 through 5. The search found just six eventual five-cycles in 9,504 selected orderings. This is an existence example in a finite model.

固定15窓は毎周ゼロに戻ります。読取時点を固定した全32,768通りでは過渡後の周期は1か3。候補を追う規則では上限5。探索した9,504列で過渡後の五周期は6列です。限定した模型での存在例です。

### Why five is the limit

Use the four base poses ABCD, BADC, CDAB, DCBA. Rotate the last three letters left by the phase q. The candidate is the zero-based trailing slot floor((h+1)/3) mod 3. When selected, move h by the shortest signed step to phase q modulo 3, keeping h modulo 9. A round repeats the same poses and returns to the initial pose.

Group the circle into triples (8,0,1), (2,3,4), (5,6,7). A move updates at most one triple. Around center a its ordered images are (a,a,a), (a−2,a+1,a+1) or (a−1,a−1,a+2). Cyclic order is preserved. Follow every point of a cycle simultaneously. They cannot merge. If a triple fills, its points can never move without a merger, fixing a point of a nontrivial cyclic permutation, impossible. Six points would therefore put two in each triple. Crossing a boundary would fill another triple. Without crossings, order within each triple is fixed, so a six-cycle is impossible. The example attains five.

## 2 · Where to ask next / 次にどこを問うか

A rotor model has two possible initial amplitudes and either zero or one missed turn. Restart independent copies with j extra turns in the reading. Observe only the final branch.

| Amplitude / 振幅 | Missed / 欠落 | j=4 | j=0 | j=1 |
|---|---:|---:|---:|---:|
| 0.0001 | 0 | 0 | 1 | 2 |
| 0.0000001 | 0 | 0 | 2 | 2 |
| 0.0001 | 1 | 2 | 1 | 1 |
| 0.0000001 | 1 | 2 | 1 | 2 |

Ask 4 first. If the answer is 0 ask 0, otherwise ask 1. The second answer distinguishes the amplitudes. Any fixed plan needs three probes in this family. The first answer tells you where to look.

最初は4。答えが0なら次は0、2なら次は1。二答目で振幅が分かります。元の複製から毎回再開でき、最後の枝だけが読める条件です。固定なら最低三問。振幅を見分けられない第一問が、次に調べる位置を教えます。

## 3 · Same endpoint / 同じ終点

The sixth TE specimen extends from two origins to seven. All 49 closures reach −1. Seven are native. In 42 trials the experiment admits a foreign first move once after verifying that the normal rule rejects it. Response and correction matrices have exact ranks 2 and 7. Each correction is the reciprocal of its response, so increased linear rank does not imply added information.

TE第六標本を7枝へ拡張。通常7件、外来の先頭操作だけを実験で特例許可した42件、全て終点は−1。応答と補正の行列のランクは有理数で2と7。各成分は互いに逆数なので、線形ランクの増加を情報の増加とはみなせません。

## Reproduce / 再現

~~~sh
python -I -B -X utf8 check_choice.py
python -I -B -X utf8 check_choice.py --full
~~~

The first checks the clock, schedules and finite transformation closure. The second adds the two numerical step sizes and exact TE transfers. Both print JSON. The clock uses a compact implementation of the [Honey](https://github.com/residual-chart-lab/honey) equations. The rotor uses the bundled [selection model](research/choice/three/selection.py) and its [license](research/choice/three/LICENSE). These exercises run separately from your notebook.

一つ目は時計と固定日程、写像の合成閉包。二つ目は数値計算の刻み二種類とTEの移植実験も実行します。いずれもJSON出力。手帳は変更しません。読取規則は実験者が指定しました。AIの意識や自発的な選好の成立を確認した実験ではありません。
