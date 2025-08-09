import numpy as np

class ROIExtractor:
    def __init__(self, roi_size=10):
        self.roi_size = roi_size
    
    def extract_roi(self, frame, center_x, center_y):
        return frame[
            center_y-self.roi_size:center_y+self.roi_size,
            center_x-self.roi_size:center_x+self.roi_size
        ]