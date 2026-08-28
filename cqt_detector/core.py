import numpy as np

class PhaseAnomalyDetector:
    def __init__(self, threshold=0.03):
        self.threshold = threshold

    def detect_anomalies(self, data, time_axis):
        # 簡易的なベースライン（移動平均など）を算出
        window_size = max(5, int(len(data) * 0.05))
        baseline = np.convolve(data, np.ones(window_size)/window_size, mode='same')
        
        # 残差（実測値とベースラインのズレ）を計算
        residuals = data - baseline
        
        # 閾値を超えるアノマリーのインデックスを特定
        anomaly_indices = np.where(np.abs(residuals) > self.threshold)[0]
        
        return {
            "time": time_axis,
            "data": data,
            "baseline": baseline,
            "residuals": residuals,
            "anomaly_indices": anomaly_indices
        }
