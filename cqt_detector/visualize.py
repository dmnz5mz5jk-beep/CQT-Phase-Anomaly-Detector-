import matplotlib.pyplot as plt

def plot_detected_anomalies(time_axis, raw_data, anomalies_info):
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 6), sharex=True)
    
    # 上段：生データとベースライン
    ax1.plot(time_axis, raw_data, label='Raw Data (with Anomaly)', color='black', alpha=0.7)
    ax1.plot(time_axis, anomalies_info['baseline'], label='Baseline Fit', color='blue', linestyle='--')
    ax1.set_ylabel('Signal')
    ax1.legend()
    ax1.grid(True)
    
    # 下段：残差と検出されたアノマリー
    residuals = anomalies_info['residuals']
    indices = anomalies_info['anomaly_indices']
    ax2.plot(time_axis, residuals, label='Residuals', color='purple')
    if len(indices) > 0:
        ax2.scatter(time_axis[indices], residuals[indices], color='red', label='Detected Anomalies', zorder=5)
    ax2.set_xlabel('Time')
    ax2.set_ylabel('Residuals')
    ax2.legend()
    ax2.grid(True)
    
    plt.tight_layout()
    plt.show()
