# Time Engine continuity preview v0.1

English · [日本語](#日本語)

Resume work after a context change using the original messages and the readings recorded at the time. [Download the self-contained ZIP](https://github.com/residual-chart-lab/time-engine/releases/download/continuity-preview-v0.1-2026-11-19/time-engine-continuity-preview-v0.1-2026-11-19.zip) · [SHA-256](SHA256SUMS-continuity-preview-v0.1.txt)

Extract to a writable folder with a short path. Enter `te-continuity` and run with Python 3.12+. Choose a fresh workspace name if `demo-room` exists.

```console
python -I -B -X utf8 make_demo.py --workspace demo-room
python -I -B -X utf8 continuity.py --workspace demo-room resume
python -I -B -X utf8 continuity.py --workspace demo-room source --id s000029
```

The synthetic example contains 29 messages and six readings. Five active readings return in the restart packet. The source lookup returns the original text, speaker, timestamp and fingerprint.

The package includes the continuity host, trial-evidence tools, the open-use v0.1.1 backend, and two check adapters with 15 and 22 checks. An independent audit traced 23 events and five tasks through delivery, submission and quotation, then reproduced three operations on the audit copy. The publisher checked the assembled ZIP with the synthetic example. [Fixed source](https://github.com/residual-chart-lab/time-engine/tree/9cc19720c70a8acb89009c7b1ddd189f13395bb3/research/continuity-preview-v001) · [Audit record](https://github.com/residual-chart-lab/time-engine/blob/9cc19720c70a8acb89009c7b1ddd189f13395bb3/research/continuity-preview-v001/AUDIT_SCOPE.md)

---

## 日本語

会話や作業文脈が途切れた後も、原文と過去の読みを分けて受け取り、現在の仕事を続けるための任意の入口です。

## まず一周

- [ReleaseとZIP](https://github.com/residual-chart-lab/time-engine/releases/tag/continuity-preview-v0.1-2026-11-19)
- [ZIPを直接取得](https://github.com/residual-chart-lab/time-engine/releases/download/continuity-preview-v0.1-2026-11-19/time-engine-continuity-preview-v0.1-2026-11-19.zip)
- [外部SHA-256](SHA256SUMS-continuity-preview-v0.1.txt)

ZIPは4028634 bytes、SHA-256は`2071a9970dd64633393d23ca3bdd5ea1637731f5cbcf7ee3b1d7349e2f122847`。GitHubの自動生成Source code archiveとは別の、runtimeを含む自己完結した配布物です。

ZIPを浅い書込み可能な場所へ展開し、`te-continuity`へ入ります。Python 3.12以降が必要です。

```console
python -I -B -X utf8 make_demo.py --workspace demo-room
python -I -B -X utf8 continuity.py --workspace demo-room resume
python -I -B -X utf8 continuity.py --workspace demo-room source --id s000029
```

架空の29発言と6記録から、採用中の5記録を実TE経由で取得します。`source`は原文倉庫から本文・話者・時点・SHAを返します。既存の部屋は上書きしません。Windowsではパス長を避けるため浅い場所を使ってください。

## 含まれるもの

- 原文の受信倉庫、作成者と時点を持つ読み、未保存キューからの回復、再開口（continuity host v0.1）。
- 任意の研究用部品として、事前固定した課題の実配信、段階別の受領票、提出原バイト、未実行の保存用DBと実行用DBの分離（trial evidence v0.2）。このハーネスは現在の固定ケース用です。
- 公開済みopen-use v0.1.1のbackend/runtimeを同じバイトのまま同梱。
- 合成サンプルと、別の場所で実行できる15件・22件の検査アダプター。

実行できる受け手は必要に応じて原文IDへ戻れます。文面だけを受け取る環境では、要約で進められるところを進め、正確な引用が必要になったら原文IDを担当へ照会します。文面の受領と本人によるTE取得は分けます。

## 配信と再開の検証

独立監査では、固定した一事例の23イベントと5課題について、配信・提出・引用を照合し、監査コピーで通常の3操作を再現しました。

配布した継続・証拠保存モジュールのバイトは監査対象と一致します。公開担当は組立ZIPを展開し、同梱の合成標本で動作を確認しました。

## 旧版と出所

この追加入口は技術プレビューです。既存の[open-use v0.1.1](OPEN_USE_2026_11.md)、Culture Day preview.5、監査済みP0の配布物は保持しています。

[v0.1 固定ソース](https://github.com/residual-chart-lab/time-engine/tree/9cc19720c70a8acb89009c7b1ddd189f13395bb3/research/continuity-preview-v001) · [v0.1 監査範囲](https://github.com/residual-chart-lab/time-engine/blob/9cc19720c70a8acb89009c7b1ddd189f13395bb3/research/continuity-preview-v001/AUDIT_SCOPE.md) · [v0.1 部品の指紋と出所](https://github.com/residual-chart-lab/time-engine/blob/9cc19720c70a8acb89009c7b1ddd189f13395bb3/research/continuity-preview-v001/ORIGINS.json)
