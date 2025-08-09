import mediapipe as mp
import cv2
import numpy as np

class HandDetector:
    def __init__(self):
        self.mp_hands = mp.solutions.hands
        self.mp_drawing = mp.solutions.drawing_utils
        self.hands = self.mp_hands.Hands(
            model_complexity=0,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        
        # 手のランドマークの定義
        self.PALM_LANDMARKS = [0, 1, 5, 9, 13, 17]  # 手のひらの中心と付け根
        self.FINGER_TIPS = [4, 8, 12, 16, 20]       # 指先
        self.FINGER_BASES = [2, 5, 9, 13, 17]       # 指の付け根
    
    def detect_hands(self, frame):
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        return self.hands.process(frame_rgb)

    def get_landmark_coordinates(self, frame, hand_landmarks):
        h, w, _ = frame.shape
        all_landmarks = []
        
        # すべての特徴点の座標を取得
        for idx, landmark in enumerate(hand_landmarks.landmark):
            cx, cy = int(landmark.x * w), int(landmark.y * h)
            all_landmarks.append((cx, cy))
            
            # デバッグ用：特徴点の表示
            cv2.circle(frame, (cx, cy), 3, (0, 255, 0), -1)
            cv2.putText(frame, str(idx), (cx+5, cy+5), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.3, (0, 255, 0), 1)
        
        # 手のひらの中心を計算
        palm_center = np.mean([all_landmarks[i] for i in self.PALM_LANDMARKS], axis=0)
        palm_center = tuple(map(int, palm_center))
        
        return {
            'palm_center': palm_center,
            'finger_tips': [all_landmarks[i] for i in self.FINGER_TIPS],
            'finger_bases': [all_landmarks[i] for i in self.FINGER_BASES],
            'all_landmarks': all_landmarks
        }

    def draw_landmarks(self, frame, hand_landmarks):
        self.mp_drawing.draw_landmarks(
            frame,
            hand_landmarks,
            self.mp_hands.HAND_CONNECTIONS
        )