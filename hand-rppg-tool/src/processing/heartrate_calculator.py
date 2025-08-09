import numpy as np
from scipy import signal

class HeartRateCalculator:
    def __init__(self, fps=30):
        self.fps = fps
        self.low_pass = 0.8 / (0.5 * fps)   # 48BPM
        self.high_pass = 3.0 / (0.5 * fps)  # 180BPM
    
    def calculate_heartrate(self, processed_signal):
        if processed_signal is None:
            return None
            
        # バンドパスフィルタ
        b, a = signal.butter(1, [self.low_pass, self.high_pass], btype='band')
        filtered_signal = signal.filtfilt(b, a, processed_signal)
        
        # ピーク検出と心拍数計算
        peaks, _ = signal.find_peaks(filtered_signal)
        peak_intervals = np.diff(peaks)
        
        if len(peak_intervals) > 0:
            avg_interval = np.mean(peak_intervals)
            bpm = 60 * self.fps / avg_interval
            return int(bpm)
        
        return None