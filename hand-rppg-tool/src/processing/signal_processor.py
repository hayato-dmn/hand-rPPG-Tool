import numpy as np

class SignalProcessor:
    def __init__(self, buffer_size=150, fps=30):
        self.buffer_size = buffer_size  # 5秒分 (30fps x 5s)
        self.green_channel_data = []
        self.fps = fps
    
    def extract_green_channel(self, roi):
        if roi is None or not roi.any():
            return None
        return np.mean(roi[:,:,1])  # 緑色チャネルの平均値
    
    def update_buffer(self, green_value):
        if green_value is not None:
            self.green_channel_data.append(green_value)
            if len(self.green_channel_data) > self.buffer_size:
                self.green_channel_data.pop(0)
    
    def get_processed_signal(self):
        if len(self.green_channel_data) < self.buffer_size:
            return None
            
        y = np.array(self.green_channel_data)
        return y - np.mean(y)  # DC成分除去