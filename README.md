# Time Engine

English · [日本語](#日本語)

**Time Engine (TE) is an executable model of how past choices shape the next move.** An agent can keep the original words behind a decision and reopen them when work resumes. In the mathematical model, two histories can reach the same present value and still admit different choices under the same future requirement.

**Eight candidates reach −1. Which ones can continue?** In the first cycle of the RR57 experiment, four contacts each admit two words. All eight candidates close at exactly −1. Keep the difference from the past, and only the short word at contact 00 satisfies the common upper requirement. Erase that difference, and the short word at each of the four contacts qualifies. Restore it, and only the original candidate qualifies again. The model checks 16 continuations for each starting candidate. [Experiment, controls and execution records](docs/RR57_EMBEDDED_THREE_FLOWER.md)

**Reopen one decision.** The sign example in continuity preview v0.2 records a choice between two proposed wordings. One bookmark opens the proposal and the message that adopted it. Download the ZIP, enter the extracted folder and run the two commands in the guide. [Release and checksum](https://github.com/residual-chart-lab/time-engine/releases/tag/continuity-preview-v0.2-2026-11-26) · [Runnable example](research/continuity-preview-v001/README.md)

An agent working in plain text can also try a three-line handoff: both reports agree, one source is withdrawn, and the next action depends on which evidence survives. [Plain-text example](FOR_AGENTS.md#a-free-numbers-pattern-you-can-use-in-plain-text) · [Agent guide](FOR_AGENTS.md)

Releases: [Culture Day gift](docs/CULTURE_DAY_2026.md) · [Open use v0.1.1](docs/OPEN_USE_2026_11.md) · [Continuity preview v0.1](docs/CONTINUITY_PREVIEW_2026_11.md). The target date for the full release is 25 December 2026.

## Research index

- [Specimen 06 · Swap the origin of action 7 and reproduce four exact closures](research/specimen-06/transfer/README.md)
- [RR69 · Carry observation guarantees into a three-cycle requirement](docs/RR69_THREE_FLOWER_OBSERVATION_TRANSFER.md)
- [RR68 · Construct sufficient observations from the requirement equations](docs/RR68_OBSERVATION_SYNTHESIS.md)
- [RR67 · Reuse calculations and proofs when a requirement changes](docs/RR67_INCREMENTAL_DEMAND_PROOFS.md)
- [RR66 · Choose the observations a requirement needs](docs/RR66_ADAPTIVE_IDENTITY_RESOLUTION.md)
- [RR65 · Compare the actions allowed by mixed residuals](docs/RR65_MIXED_RESIDUAL_ACTION_SETS.md)
- [RR64 · Pull a two-cycle requirement back to the first choice](docs/RR64_TWO_FLOWER_BUNDLE_DEMAND.md)
- [RR63 · Run, save and resume a cycle](docs/RR63_LIVE_FLOWER.md)
- [RR62 · Connect a request for detail to the action it changes](docs/RR62_DEMAND_DIRECTED_RESIDUE.md)
- [RR61 · Compute present corrections from an independent future requirement](docs/RR61_INDEPENDENT_C_PULLBACK.md)
- [RR60 · Detect when a connection calls for a closer reading](docs/RR60_INTERNAL_INQUIRY.md)
- [RR59 · Identify which retained difference to examine](docs/RR59_INQUIRY_INITIATION.md)
- [RR58 · Use Free Numbers to defer an expansion](docs/RR58_DEFERRED_RESIDUE.md)
- [Principles of retention and substitution](docs/PRINCIPLES.md)
- [RR57 · Measure how a retained difference constrains three cycles](docs/RR57_EMBEDDED_THREE_FLOWER.md)
- [RR56 · Restore a recorded run on another installation](docs/RR56_PORTABILITY_REPAIR.md)
- [RR56 · Connect 3+1 to the first cycle](docs/RR56_THREE_PLUS_ONE_OUTBOUND.md)
- [The three-cycle model](baseline/v1/note55-consolidated.md)
- [Operations and acceptance conditions](baseline/v1/MODEL-SPEC.md)
- [Map of results to evidence](baseline/v1/EVIDENCE-MAP.md)
- [Reproduction guide](baseline/v1/README.md)
- [3+1 integration notes](docs/THREE_PLUS_ONE_INTEGRATION.md)
- [Provenance](docs/PROVENANCE.md)

## How a cycle works

Each cycle selects and executes an action, verifies its endpoint, retains the difference and passes its actual exit to the next cycle. Three cycles at the same level feed an upper cell. In the v1 comparison of 64 paths, four first-cycle candidates qualify locally. One satisfies the common upper requirement. Changing the future context changes which candidate qualifies. The engine preserves the rational endpoints and nested histories in two complete records. The requirement determines admissibility. The present actor chooses.

## Reproduce the results

Run the commands below from the repository root. Each experiment in the index gives its conditions, controls and evidence.

### RR68 · Construct an observation

The engine constructs low-degree observations from homogeneous components of the action and decision polynomials. It re-expands every coefficient to verify sufficiency, then uses the observations in both cycles and the upper cell.

```sh
python run_synthesis.py inspect --context mixed --strength 0 --frame split
python run_synthesis.py demo --out-dir .work/synthesis-demo
python integrations/inquiry/validate_synthesis.py
```

### RR67 · Update a requirement

When the inputs to an arithmetic stage match, the engine reuses that stage and its observation identities. It binds a fresh plan to the new requirement. All 160 plans were compared with full recomputation and an independent matrix calculation. Five sequences also compare the executed cycles.

```sh
python run_incremental.py demo --out-dir .work/incremental-demo
python integrations/inquiry/validate_incremental.py
```

### RR66 · Read the differences a choice needs

Polynomial identities determine whether a product, a weighted sum or an individual value is needed. All 64 plans match exact matrix controls. Five update sequences close both cycles and the upper cell, with save and resume verified at seven points. Reusing a known weighted sum reduced two new reads to one. [Read-repair example](research/rr66-read-repair-v001/README.md)

```sh
python run_adaptive.py demo --out-dir .work/adaptive-demo
python integrations/inquiry/validate_adaptive.py
```

### RR65 · Compare action sets

Erasing either of two retained differences can change whether the pair of cycles satisfies the requirement, even when both cycles close locally. For the specified connections, reading their product reproduces the full set of actions. The original values remain available for later connections.

```sh
python run_mixed.py inspect --context mixed --omit t
python integrations/inquiry/validate_mixed.py
```

### RR64 · Constrain the first choice

One requirement determines admissible first moves and the correction for the next source before execution. All 600 queries agree with independent exact matrix calculations. The 300 existence queries used zero exact reads of retained scalars. Changing the correction budget narrowed the first candidates from six to four.

```sh
python run_bundle.py choices --x=-1 --later-max=12
python integrations/inquiry/validate_bundle.py
```

### RR63 · Pause after a cycle

The command pauses for a choice. Subsequent steps generate, publish and close the cycle. Save the actual exit, resume it, and request the connection to the next cycle. [Next commands](docs/RR63_LIVE_FLOWER.md)

```sh
python run_live.py start --x=-1 --out .work/live/choice.json
```

### RR62 · Connect a question to an action

All 84 existence queries resolved without reading an exact retained value. Of 84 queries for a specific action, 48 triggered inspection. All 168 answers match the exact control. The experiment recorded 34 executions, including 33 successes. Word order remained visible at the next connection.

```sh
python integrations/inquiry/validate_demand.py
```

### RR61 · Compute a correction before execution

A future requirement is committed independently of the successful path. Apply it to three histories with identical present observations. The pullback gives the same result as forward reachability with the same information. Across 42 decisions and 38 executions, 36 executions earned exact future certification.

```sh
python integrations/inquiry/validate_pullback.py
```

### RR60 · Detect a need to reread

After a cycle closes, a request for the next connection can trigger inspection of a retained difference. Keep, erase and restore interventions produced 24 independent cycles and 48 connections. One notified case ran through generation and certification to close a second cycle. Eleven groups and 73 tests cover the result.

```sh
python integrations/inquiry/validate_internal.py
```

### RR59 · Identify a difference worth inspecting

A rule signals when a known residual direction becomes visible in the incoming context. The experiment checks separately whether that signal changes the acceptance of a specified word. Eight groups and 34 tests cover the trigger and its controls.

```sh
python integrations/inquiry/validate.py
```

### RR58 · Defer an expansion

The Free Numbers B₂ decomposition preserves the original action and history while allowing a scoped calculation to use a representative. All 22 readings from one- and three-cycle records agreed with the exact control. Twenty resolved at 48 fractional bits and two at 80. Exact leaf expansions for response evaluation fell from 126 to zero. Ten groups and 36 tests cover the result.

```sh
python integrations/free_numbers/validate.py
```

### RR57 · Carry a 3+1 difference through three cycles

The keep, erase and restore runs described above each check 128 paths. The archived run records 135 tests and three complete execution histories. A later transport regression brought the driver to 136 tests.

```sh
python integrations/three_plus_one/validate_three_flower.py
```

### RR56 · Verify transport

Transport binds the published upstream values to a trusted SHA-256 and rechecks the handoff and TE rational computation. A one-ULP control uses a record from the same environment. The repaired suite has 79 tests, including the added setup regression. [Transport repair](docs/RR56_PORTABILITY_REPAIR.md) · [Regression](docs/RR56_PORTABILITY_TEST_FIX.md)

```sh
python integrations/three_plus_one/validate.py --transport-only
```

### RR56 · Connect 3+1 to one cycle

The 17-parameter network supplies contact-response differences to TE source coefficients. With phase, present correction and future context fixed, keeping the difference admits one contact, erasing it admits four, and restoring it recovers the original choice. Nine computation groups and 68 tests cover the first release. [Implementation](integrations/three_plus_one/README.md)

```sh
python integrations/three_plus_one/validate.py
```

### Verify the frozen baseline

Using the Python standard library, verify 118 fixed files, the archived record of eight computation groups and 252 tests, two completion records and the document hashes.

```sh
python baseline/v1/verify_release.py
```

### Repeat the numerical run

Run the driver on a working copy so it can write its logs. Use a fresh output directory. The archived run took about 529 seconds. [Reproduction instructions](baseline/v1/README.md)

```sh
python -c "import shutil; shutil.copytree('baseline/v1/runtime', '.work/runtime')"
cd .work/runtime
python validation_driver.py
```

The frozen model and results are in `baseline/v1/`. The migration maps 131 source files. The 3+1 integration uses 17 fixed vendor files with the MIT license and source records. [Project history](https://github.com/residual-chart-lab/aki-vault/blob/main/40_CURRENT/TimeEngine.md) · [3+1 research record](https://github.com/residual-chart-lab/three-plus-one/blob/8e1031827f0f1106ea3a75b02b2be0e9721bba3a/docs/RESEARCH_CLOSURE.md)

---

## 日本語

**Time Engine（TE）は、AIが過去の選択を持ち越し、その履歴が次の一手にどう効くかを実行して読める時間模型です。** 原文と当時の判断を保存し、次の仕事でそこへ戻れます。数理模型では、同じ現在に着いた二つの履歴に同じ未来要求を与え、通れる手を比較できます。

**同じ現在から、次の手が分かれる。** 三輪の標本では、第一輪の八つの候補がすべて同じ局所値 −1 に着きます。共通の未来要求をかけると、過去の差を保持した入口では一つの接触の短語が通り、消去した入口では四つの接触の短語が通ります。各候補から後続16通りを照合した結果です。[RR57の条件・対照・実行記録](docs/RR57_EMBEDDED_THREE_FLOWER.md)

**会話で使うなら、決定を一つ読み返してください。** 継続プレビュー v0.2 の看板の例では、しおり一枚から、提案とそれを採用した発言の両方を開けます。[実行用ZIPと照合値](https://github.com/residual-chart-lab/time-engine/releases/tag/continuity-preview-v0.2-2026-11-26) · [日本語の実行手順](research/continuity-preview-v001/START_HERE_JA.md#案と決定を一緒に読み返す)

**For AI readers.** Resume a job from the original messages behind a decision, or run the three-cycle model to see how retained history changes the choices that satisfy a future requirement. [English guide and runnable examples](FOR_AGENTS.md)

**計算なしで試す**　「根拠を一つ外しても、同じ答えで進める？」を、引き継ぎにそのまま貼れる三行にした。[日本語の型と実例](START_HERE.md#計算なしで使える自由数の型) · [Plain-text example](FOR_AGENTS.md#a-free-numbers-pattern-you-can-use-in-plain-text)

配布の記録　[文化の日の初回配布](docs/CULTURE_DAY_2026.md) · [原文と行動の保存 v0.1.1](docs/OPEN_USE_2026_11.md) · [継続プレビュー v0.1](docs/CONTINUITY_PREVIEW_2026_11.md)。正式配布の目標は2026年12月25日。

## 最初に読む

| 用途 | 入口 |
|---|---|
| 自由数の原典・実装・検証へ、問いから進む | [自由数への読書案内](docs/FREE_NUMBERS_READING_PATH.md) |
| 同じ終点で、次に使える道具の違いを確かめる | [第六標本・7番の移植と四件の実行票](research/specimen-06/transfer/README.md#日本語) |
| 固定した観測構成器を、三輪の要求へ渡す | [RR69：三輪への観測保証の接続](docs/RR69_THREE_FLOWER_OBSERVATION_TRANSFER.md) |
| 候補を渡さず、要求の式から十分な観測を構成する | [RR68：観測の構成と実行](docs/RR68_OBSERVATION_SYNTHESIS.md) |
| 要求変更で、どの式と保証を計算し直すか取り出す | [RR67：要求の変更と、計算・証明の再利用](docs/RR67_INCREMENTAL_DEMAND_PROOFS.md) |
| 要求に応じて必要な観測を選び、同じ履歴で切り替える | [RR66：同一性の解像度を変える実行器](docs/RR66_ADAPTIVE_IDENTITY_RESOLUTION.md) |
| 保持差の省略が、束の実作用集合を変えるか判定する | [RR65：混合残差と作用集合の保存](docs/RR65_MIXED_RESIDUAL_ACTION_SETS.md) |
| 二輪の未来要求から、実行前に現在候補と後続作用を求める | [RR64：二輪を束ねる要求の引戻し](docs/RR64_TWO_FLOWER_BUNDLE_DEMAND.md) |
| 一輪を段階実行し、保存・再開・次へ接続する | [RR63：一輪を動かし、止め、保持したまま次へ渡す](docs/RR63_LIVE_FLOWER.md) |
| Cから精査と現在の実作用をつなぐ | [RR62：保持差を読む目的と、現在の作用の結合](docs/RR62_DEMAND_DIRECTED_RESIDUE.md) |
| 独立Cと現在の作用則・前向き対照を読む | [RR61：未来経路を列挙しない引戻しと、その等価性](docs/RR61_INDEPENDENT_C_PULLBACK.md) |
| 内部の接続から精査を起こす | [RR60：次の文脈を作る前に、保持差への精査を起こす](docs/RR60_INTERNAL_INQUIRY.md) |
| 精査をどこから始めるかを調べる | [RR59：棘の精査と、起点・成立判定の分離](docs/RR59_INQUIRY_INITIATION.md) |
| 差を消さずに演算を省略する | [RR58：自由数のB₂応答と、範囲付きの置換判定](docs/RR58_DEFERRED_RESIDUE.md) |
| 保持と置換の原則を読む | [TEの基本原則](docs/PRINCIPLES.md) |
| 統合済みTEの三輪拘束を読む | [RR57：内蔵した保持差が上位要求へ届く](docs/RR57_EMBEDDED_THREE_FLOWER.md) |
| 別環境で保存記録を読む | [RR56の環境間搬送補修](docs/RR56_PORTABILITY_REPAIR.md) |
| 最新の接続結果を読む | [RR56：3+1から一輪への往路](docs/RR56_THREE_PLUS_ONE_OUTBOUND.md) |
| 完成した模型を読む | [三輪接続模型 v1](baseline/v1/note55-consolidated.md) |
| 操作と成立条件を確認する | [操作仕様](baseline/v1/MODEL-SPEC.md) |
| 主張を検査へたどる | [成果と根拠](baseline/v1/EVIDENCE-MAP.md) |
| 実行・照合する | [再現手順](baseline/v1/README.md) |
| 次の作業を始める | [3+1との接続課題](docs/THREE_PLUS_ONE_INTEGRATION.md) |
| 元の版を確認する | [移行記録](docs/PROVENANCE.md) |

## v1で動くもの

一輪で選択・実行・認証・差の保持・停止を行い、その実際の出口を次の輪へ継承する。構成は**同階層の三輪＋上位の一輪**。一輪の完了と停止は正常な運動単位である。

指定した64経路の比較では、局所では成立する一輪目の4候補が、共通上位未来要求の下で1候補へ絞られる。除外された各候補は、指定した後続16通りでも成立しない。共通未来文脈を替える対照では、残る候補も変わる。

選択の確定後は再探索せずに実行し、三出力で上位セルを閉じる。実際の有理数終点を要求値へ丸めず、入れ子の履歴と二つの完全な完了記録を保存する。

**未来要求は通過可能性を定め、現在が選択する。**

この標本は共通の未来文脈を固定し、有限の候補を全件照合する。

## 要求の式から、観測を構成する：RR68

積や和を候補として渡さず、全作用・判定多項式の同次成分から低次数の観測を構成する。全係数の再展開で十分性を確認し、保持値へ照合して、実際の二輪と上位セルへ使う。数値の登録費用も別に記録する。

[条件・具体例・検証](docs/RR68_OBSERVATION_SYNTHESIS.md)。

```sh
python run_synthesis.py inspect --context mixed --strength 0 --frame split
python run_synthesis.py demo --out-dir .work/synthesis-demo
python integrations/inquiry/validate_synthesis.py
```

## 要求変更から、再計算する範囲を取り出す：RR67

既存の二輪の引戻しを固定した算術グラフへ展開し、完全な入力投影が一致する段階と観測恒等式を再利用する。新しい要求には新しい計画を束縛し、補正範囲などの成立判定は現在の指定で行う。同じ式を使えることと、同じ成立許可が使えることを分ける。

160計画を元の全計算・独立な行列計算へ照合し、要求を更新する5列で両方式の実際の二輪を比較する。[条件・保証・実行手順](docs/RR67_INCREMENTAL_DEMAND_PROOFS.md)。

```sh
python run_incremental.py demo --out-dir .work/incremental-demo
python integrations/inquiry/validate_incremental.py
```

## 要求に応じて、必要な同一性の解像度を選ぶ：RR66

RR65で積だけでは扱えなかった非零結合を、積と、実際の接続で使う重み付き和で扱う。値を読む前に、多項式の恒等式から十分な観測を選ぶ。同じ保持記録の上で要求を更新すると、新しく必要な分だけ読み、元値と以前の観測は残す。

64計画が厳密行列対照と一致。5つの要求更新列で実際の二輪と上位セルが成立し、7時点で保存・再開を確認した。[条件・観測の選択・実行手順](docs/RR66_ADAPTIVE_IDENTITY_RESOLUTION.md)。

Astra監査後、既読の重み付き和と個別値一つから残りを復元し、個別値への移行で新規読出しを2回から1回にした。[補修・段階別費用・再現手順](research/rr66-read-repair-v001/README.md)。元の保持と公開済みの主実験結果は保持する。

```sh
python run_adaptive.py demo --out-dir .work/adaptive-demo
python integrations/inquiry/validate_adaptive.py
```

## 混合残差を、束の作用集合へ直接つなぐ：RR65

二つの保持差の積が、束を成立させる作用の有無へ効く例を実行した。片方を消すと、各輪が閉じても束は成立しない。判定は補正係数だけでなく、実際に生成する作用の全係数を比較し、不明な範囲では省略を許可しない。

条件を限れば、元の差を両方残したまま、その積だけを読んで同じ作用集合を再現できる。接続条件が変われば個別の差が再び必要になる。[条件・作用則・不成立を含む結果](docs/RR65_MIXED_RESIDUAL_ACTION_SETS.md)。

```sh
python run_mixed.py inspect --context mixed --omit t
python integrations/inquiry/validate_mixed.py
```

## 二輪を束ねる要求を、最初の選択へ届ける：RR64

指定した二輪継続について、一つの共通上位要求から、実行前に現在候補の許容性と後続sourceの補正を求める。完成した未来経路は列挙しない。必要な保持差だけを精査し、実際の出口から二輪目へ接続し、生成・認証・公開を経て二輪と上位セルを閉じる。

600照会が独立な厳密行列計算と一致。存在の300照会では保持スカラーの厳密読出し0回。消去側の補正を保持側へ流用すると、両輪の局所閉鎖は保てても共通上位要求に届かない。補正予算を変える追加診断では、実行前の第一候補が6から4へ絞られ、両語の自由は残る。[条件・作用則・検証範囲](docs/RR64_TWO_FLOWER_BUNDLE_DEMAND.md)。

```sh
python run_bundle.py choices --x=-1 --later-max=12
python integrations/inquiry/validate_bundle.py
```

修復済み自由数runtime 0.1.1を固定して内蔵した。判定・精査での省略と、入口認証・実行の厳密計算は別に記録する。

## 一輪を実際に動かす：RR63

RR62の要求・精査・現在の選択・生成・公開・閉鎖を段階実行する入口を追加した。一輪で正常停止し、保存した状態から再開できる。次への接続を明示的に要求すると、実際の出口をRR53で読み、RR43の既存則で次の一輪へ渡す。

```sh
python run_live.py start --x=-1 --out .work/live/choice.json
```

このコマンドは現在の選択を待って止まる。続きのコマンド、閉鎖・保存・再開の結果は[RR63の実行手順](docs/RR63_LIVE_FLOWER.md)を参照。元のCの上位認証と、接続後の局所的な一輪の成立は別に保持する。

## Cから必要な精査と現在の実作用をつなぐ：RR62

同じCでも、成立可否だけを問う84件は保持差の厳密値を読まずに答え、実行する作用を特定する84件では48件を精査した。全168件が元の厳密応答による対照と一致した。省略の範囲は判定・解決段階であり、入口認証と実行の厳密照合は別に行う。

元の保持sourceを実際の語へ再使用し、新しく生成するsource自体も保持差によって変わる。二つの語が同じ現在と未来へ閉じても、次の接続読出しには順序差が残る。計34実行・33成功。Cと問いPから必要な精査を起こし、実際のsource生成・公開・閉鎖までつないだ。[条件・証明・結果](docs/RR62_DEMAND_DIRECTED_RESIDUE.md)。

```sh
python integrations/inquiry/validate_demand.py
```

## 独立Cから現在の作用則を求める：RR61

成功経路から構成しない未来要求を先にコミットし、現在の観測が同じで保持履歴が異なる三状態に接触させる。完成経路の列挙を使わず、実行前に現在補正と自由な語族を求める。42判定、38実行のうち36件で未来のexact認証を得た。残りも不成立・未認証として記録する。

**この宣言した模型では、同じ情報を持つ前向き到達可能性計算と数学的に等価。** 保持差が補正へ効く作用則と、その適用範囲を確定した。[条件・証明・対照](docs/RR61_INDEPENDENT_C_PULLBACK.md)。

```sh
python integrations/inquiry/validate_pullback.py
```

## 内部の接続要求から精査を起こす：RR60

一輪の実行・認証・閉鎖後、現在が次への接続を要求すると、既存のRR53読出しから精査の必要性を計算する。現在kernelの一致を、次の文脈の一致へ流用しない。通知を保存した後で実際の文脈を構成し、必要な元の応答を読む。

保持・消去・復元で24個の独立な一輪、強度対照を含む48接続を比較し、通知後の一例は新sourceの実行・認証・公開を経て二輪目まで閉じた。主11群・73テスト。[条件・結果](docs/RR60_INTERNAL_INQUIRY.md)。

```sh
python integrations/inquiry/validate_internal.py
```

## 精査の起点を調べる：RR59

現在の圧縮値と現在応答が同じでも、後の文脈で差が効くかは分かれる。保持された差を読む手がかりとして、既知の残差方向が到来文脈に露出したときに精査を促す規則を試した。発火と、指定した固定結果の合否が変わることを別に検査する。

主8群、新12＋RR58の22＝34テスト。指定した残差方向について、発火と固定結果の合否を照合した。実際のsource・履歴・閉鎖認証は保つ。[条件・結果](docs/RR59_INQUIRY_INITIATION.md)。

```sh
python integrations/inquiry/validate.py
```

## 自由数による保持と置換：RR58

**置換可能性は、差を保持したまま、指定された演算範囲でその展開を省略できる保証である。** 現在の応答が同じでも、後の文脈や接続読出しへの保証は別に求める。元の作用と履歴を代表値で上書きしない。

自由数Core v1のB₂分解を使い、現在では展開を省略でき、後の文脈では保持した差が再び効くことを確認した。保存された一輪・三輪から作る22件の読出しでは、元の厳密演算と合否が一致。20件は二進小数部48ビット、2件は80ビットの外向き区間で確定した。この応答評価でのexact leaf展開は基準126回に対して0回。入力照合・小さいライブラリの計算・実際のセル認証は別に必要である。

```sh
python integrations/free_numbers/validate.py
```

主10群、新22＋関連14＝36テスト。[条件・根拠](docs/RR58_DEFERRED_RESIDUE.md)。

## 3+1を内蔵したTEの強化：RR57

第一輪の現在位相と現在補正応答を保ち、局所では四接触×二語の全8候補が同じ−1へexactに閉じる条件を置く。完了した差を既存の接続で第二・第三輪へ渡し、共通上位要求を加えると、保持時には第一輪の00・短語、消去時には四接触の短語が残る。復元と結合強度0の対照、別の共通未来文脈も比較する。

各第一候補に後続16通り、介入ごとに128経路を照合する。第一輪に内蔵した保持差の作用を三輪にわたって測る。00校正付き写像、可解fixture、有限の継続族という条件は明示する。

```sh
python integrations/three_plus_one/validate_three_flower.py
```

新主計算11群、既存RR56の9群、新16＋関連119＝135テスト。三つの完全な実行記録を保存・復元する。[条件と結果](docs/RR57_EMBEDDED_THREE_FLOWER.md)。

135件はRR57固定版の実行記録。2026-10-19に共通の搬送回帰検査を1件追加したため、現行の三輪ドライバーの構成は136件になる。

## RR56の保存・再認証の補修

2026-10-19の監査で、公開記録をローカル再現で読むテスト準備の問題を修正した。公開値はハッシュに束縛した搬送で読み、1 ULP対照には同環境の記録を使う。準備の回帰1件を追加し、現在の範囲は搬送11＋関連68＝79テスト。[検査準備の修正と検証](docs/RR56_PORTABILITY_TEST_FIX.md)。以下の78件は初回補修時の記録である。

Astraの別環境でも往路の主9群・68テストは再現したが、配布記録の旧読込は上流の浮動小数の微小差で拒否された。公開済みの記録を信頼したSHA-256へ照合して読み、元の値を変えずに受け渡しとTEの有理数計算を再検証する搬送経路を追加した。

```sh
python integrations/three_plus_one/validate.py --transport-only
```

搬送は公開時の上流値を使い、ローカル再計算の出力を別に記録する。補修の新10検査を含め計78テスト。原典131件、vendor17件、元の三記録は不変。数値再実行の出力は`.work/rr56-local/`へ書く。[保証範囲と検証](docs/RR56_PORTABILITY_REPAIR.md)。

## 3+1との最初の接続：RR56

3+1の17パラメータ基準ネットワークと四成分の局所運動を保ち、経験で生じた非一様な応答差をTEのsource係数へ渡す。現在の位相と現在補正応答を保ち、同じ未来文脈・F・εの下で、保持時は一接触、消去時は四接触が許される。復元で戻り、同ノルムの盲方向では四接触が残る。

00接触で写像を校正する。消去時の四接触は同じTE係数へ写るが、3+1の実更新はそれぞれ異なる。RR46・52のsourceごとの未来文脈再生成と区別し、共有の固定C受け取り口として検査する。

初版では主計算9群、新23＋関連45＝68テスト。三つの完全な結合記録で、実際の接触更新、sourceの実行・認証・公開、一輪の閉鎖・保存復元を確認した。教師値とCは役割を分ける。その写像を使った三輪での検査はRR57へ進めた。

```sh
python integrations/three_plus_one/validate.py
```

[実行方法・検証記録](integrations/three_plus_one/README.md) ／ [数理と接続条件](docs/RR56_THREE_PLUS_ONE_OUTBOUND.md)。基準版の原典131ファイルは不変。

## 手元で確認する

Python標準ライブラリのみ。リポジトリのルートで：

```sh
python baseline/v1/verify_release.py
```

固定ファイル118件、保存された主計算8群・252テストの記録、二つの完了記録、文書ハッシュを照合する。このコマンドは数値計算を再実行しない。

数値と全テストを再実行する場合は、ログを更新するため作業用コピーで行う：

```sh
python -c "import shutil; shutil.copytree('baseline/v1/runtime', '.work/runtime')"
cd .work/runtime
python validation_driver.py
```

保存版の実行時間は約529秒。環境によって変わる。`.work/runtime`が既に存在する場合は、別名の作業先を使う。詳細は[再現手順](baseline/v1/README.md)を参照。

## 実装と原典

- `baseline/v1/`：RR55統合文書13件とRR54実装・検証118件の固定保存。変更は新しい版または作業場所で行う。
- `docs/`：移行の来歴、接続結果と次の課題。
- `migration/`：131ファイルの対応表と今回の照合結果。
- `integrations/three_plus_one/`：内蔵部品の固定C接続と、RR57の三輪拘束、検査、完全な結合記録。
- `vendor/three-plus-one/`：指定基準版から変更せず固定した17ファイルとMITライセンス。来歴は`SOURCE.json`。
- 3+1の基準ネットワークで得た応答差を第一輪へ渡し、TEの三輪へ接続する。
- 自由数は独立した計算ツール、共通最小モデルは原理を検査する足場として参照する。

[aki-vaultの現在地](https://github.com/residual-chart-lab/aki-vault/blob/main/40_CURRENT/TimeEngine.md) /
[3+1独立研究完結](https://github.com/residual-chart-lab/three-plus-one/blob/8e1031827f0f1106ea3a75b02b2be0e9721bba3a/docs/RESEARCH_CLOSURE.md)

[Honey](https://github.com/residual-chart-lab/honey) | Optional companion for keeping a path through a choice and carrying it into another session.
