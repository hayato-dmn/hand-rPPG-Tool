import numpy as np
import cv2

class SignalVisualizer:
    def __init__(self, width=640, height=200):
        self.width = width
        self.height = height
        self.canvas = np.ones((height, width, 3), dtype=np.uint8) * 255  # 白い背景に変更
        
    def update(self, green_signal, processed_signal, peaks=None):
        self.canvas.fill(255)  # 白で塗りつぶし
        
        if len(green_signal) > 1:
            # 生の信号（緑）
            self._draw_signal(green_signal, (0, 100, 0))  # 濃い緑に変更
            
            # フィルター後の信号（青）
            if processed_signal is not None:
                self._draw_signal(processed_signal, (100, 0, 0))  # 濃い青に変更
                
                # ピーク（赤）
                if peaks is not None:
                    for peak in peaks:
                        if peak < len(processed_signal):
                            x = int(peak * self.width / len(processed_signal))
                            cv2.circle(self.canvas, (x, self.height//2), 3, (0, 0, 255), -1)
        
        # グリッド線の追加（薄いグレー）
        self._draw_grid()
        
        return self.canvas
        
    def _draw_signal(self, data, color):
        # 信号を正規化して描画
        normalized = (data - np.min(data)) / (np.max(data) - np.min(data) + 1e-10)
        points = []
        
        for i in range(len(data)):
            x = int(i * self.width / len(data))
            y = int((1 - normalized[i]) * self.height)
            points.append([x, y])
            
        points = np.array(points, dtype=np.int32)
        cv2.polylines(self.canvas, [points], False, color, 2)  # 線の太さを2に変更
    
    def _draw_grid(self):
        # 水平グリッド線
        for y in range(0, self.height, 50):
            cv2.line(self.canvas, (0, y), (self.width, y), (200, 200, 200), 1)
        
        # 垂直グリッド線
        for x in range(0, self.width, 50):
            cv2.line(self.canvas, (x, 0), (x, self.height), (200, 200, 200), 1)