# CQT-Phase-Anomaly-Detector

ノイズの多い量子系やシミュレーションログから、構造的な位相アノマリー（幾何学的歪み）を検出してフィルタリングするためのPythonツールです。自己参照トポロジーの概念と、実用的な時系列解析を橋渡しします。

## 概要

NISQ（ノイズフルな中規模量子）デバイスやオープン量子系において、標準的なノイズモデル（リンドブラッド方程式や確率的デコヒーレンスなど）は、環境からの外乱を「外側のノイズ」として扱います。

**CQT-Phase-Anomaly-Detector** は異なるアプローチを取ります。観測装置とシステムを「統合された一つの閉じた自己参照ループ」としてモデリングします。有限な系が自身の因果的履歴を継承・処理しようとする際、解像度の限界やトポロジカルな制約によって、標準的なランダムノイズとは異なる微小な幾何学的位相のズレ（アノマリー）が生じます。

本ライブラリは、標準的な減衰や緩和のベースラインから、こうした特定の構造的乖離を検出し、フィルタリングおよび可視化するためのツールを提供します。

## 特徴

- **アノマリー検出:** 量子データ中のランダムではない周期的な位相の偏りや構造的乖離を特定します。
- **残差解析:** 標準的なベースライン減衰と、トポロジカルなアノマリー成分を自動で分離します。
- **可視化:** 実測値、ベースライン適合値、検出されたアノマリーを比較する、論文・プレゼン用のクリーンなグラフを描画します。

## Quick Start

Here is a basic example of how to generate synthetic quantum relaxation data with an injected structural anomaly and detect it using the core module:

```python
import numpy as np
from cqt_detector import core, visualize

# 1. Generate synthetic quantum relaxation time-series data with an anomaly
t = np.linspace(0, 10, 1000)
baseline_decay = np.exp(-t)
anomaly_signal = 0.05 * np.sin(5 * t) * np.exp(-t / 2)  # Injected geometric anomaly
raw_data = baseline_decay + anomaly_signal

# 2. Initialize and run the CQT Phase Anomaly Detector
detector = core.PhaseAnomalyDetector(threshold=0.03)
anomalies = detector.detect_anomalies(raw_data, time_axis=t)

# 3. Visualize the results
visualize.plot_detected_anomalies(t, raw_data, anomalies)

## インストール

リポジトリをクローンし、必要な依存関係をインストールします：

```bash
git clone [https://github.com/YOUR_USERNAME/CQT-Phase-Anomaly-Detector.git](https://github.com/YOUR_USERNAME/CQT-Phase-Anomaly-Detector.git)
cd CQT-Phase-Anomaly-Detector
pip install -r requirements.txt
