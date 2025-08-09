import cv2

class Display:
    @staticmethod
    def draw_landmarks(frame, cx, cy, heart_rate=None):
        cv2.circle(frame, (cx, cy), 5, (0, 255, 0), -1)
        if heart_rate:
            cv2.putText(
                frame,
                f"Heart Rate: {heart_rate} BPM",
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )