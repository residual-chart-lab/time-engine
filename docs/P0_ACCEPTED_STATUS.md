# P0 acceptance record

English · [日本語](#日本語)

The finite three-cycle package passed an independent audit and an instruction-only trial with a first-time AI recipient. [Run the package](P0_STARTUP.md)

The audited revision is `f60fad90fcadaccf438c29a2f1a21bbf532dfea3`. It packages 422 source files from `1c185365bfcb2ea9f6c52c73ba263cf48c356d32`. From the build script’s directory in the audited checkout, run:

```text
python -I build_candidate.py --output-dir .work/p0-build
```

The Linux rebuild in a fresh output directory matched the Windows ZIP byte for byte. The archive is 3,498,756 bytes and its SHA-256 is `91d9218bd368d7987e13ac2a14440ad38ed84d0d227b1102f225fdb0ef89fc4d`. The audit exercised changes of requirement and five modified checkpoints. [Independent report](https://github.com/residual-chart-lab/time-engine/blob/1583d9a84800ed0259340db4eb1f07fcc4c5e8a0/research/astra-e2-p0-audit-2026-10-24/REVIEW.md)

On Windows with Python 3.12.14, a first-time recipient saved after the first cycle, reopened the same state in a separate process, then closed all three cycles and the upper cell. The final state was `STOPPED` with nine inventory items. The initial lookup used four numeric reads. Restoring the requirement used zero additional reads. [Startup check](../research/p0-startup-guide-v001/startup-check.json)

---

## 日本語

2026-10-24。有限三輪模型の技術配布候補P0は、E2/P0の独立監査と、初見AI一つによる手順書からの受入試験を通過した。現在の起動案内は [P0_STARTUP.md](P0_STARTUP.md)。

## 固定しているもの

- 監査対象：`f60fad90fcadaccf438c29a2f1a21bbf532dfea3`。
- main統合：`50682f53d461c675d0adf54e6d62f68d7507fd57`。内容は監査対象と同じ。
- ZIP：3,498,756 bytes、SHA-256 `91d9218bd368d7987e13ac2a14440ad38ed84d0d227b1102f225fdb0ef89fc4d`。
- 固定した内側のsource：`1c185365bfcb2ea9f6c52c73ba263cf48c356d32`、422ファイル。

同梱文書は配布候補作成時の記録です。固定したP0をソースから再構築するには次を使います。

```text
python -I build_candidate.py --output-dir .work/p0-build
```

## 独立監査

[Astraの固定報告](https://github.com/residual-chart-lab/time-engine/blob/1583d9a84800ed0259340db4eb1f07fcc4c5e8a0/research/astra-e2-p0-audit-2026-10-24/REVIEW.md)はPASS。Linuxで新8テスト、要求変更、復旧改変5例の拒否、展開物からの受入と再構築を確認した。Windows候補とLinux再構築のZIPは全バイト一致した。

初回再構築の成功ログと後刻のZIP実体が食い違った一件は原因未特定。別出力先での再構築と実ファイルの全バイト一致を確認した事実と区別し、報告に残している。

## 初見AIの受入

履歴を渡さない別AIを一つ起動し、P0 ZIPと短い課題文から試験した。Windows/Python 3.12.14で、次が成立した。

- 不成立の要求への変更と実行拒否、元要求への復帰。
- 初回読出し4、復帰後の追加数値読出し0。
- 第一輪完了で保存し、別プロセスで同じ状態へ復旧。
- 三輪と上位セルの認証完了、STOPPED、在庫9。

初見の受け手が起動から再開、三輪と上位セルの停止まで実行しました。使ったPythonの指定方法と作業フォルダーは起動案内に収録しています。

## 起動案内の確認範囲

[確認記録](../research/p0-startup-guide-v001/startup-check.json)。PowerShellで、配布物外の空白を含む作業フォルダーから、Python 3.12.14での照合、3.14.3でのUNBOUND起動と既存CLOSED1記録からの再開を確認した。

LinuxでのP0の動作は上記の独立監査に記録されています。
