from camera.capture import Camera
from detection.hand_detector import HandDetector
from detection.roi_extractor import ROIExtractor
from processing.signal_processor import SignalProcessor
from processing.heartrate_calculator import HeartRateCalculator
from visualization.display import Display
import cv2

def main():
    # コンポーネントの初期化
    camera = Camera()
    hand_detector = HandDetector()
    roi_extractor = ROIExtractor(roi_size=10)
    signal_processor = SignalProcessor(buffer_size=150, fps=30)
    hr_calculator = HeartRateCalculator(fps=30)
    display = Display()

    if not camera.is_initialized:
        print("カメラを開けません。")
        return

    while True:
        # フレーム取得
        frame = camera.read_frame()
        if frame is None:
            print("フレームを取得できません。")
            break

        # 手の検出
        results = hand_detector.detect_hands(frame)
        
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                # 特徴点の座標を取得
                cx, cy = hand_detector.get_landmark_coordinates(frame, hand_landmarks)
                
                # ROIの抽出
                roi = roi_extractor.extract_roi(frame, cx, cy)
                
                # 信号処理
                green_value = signal_processor.extract_green_channel(roi)
                signal_processor.update_buffer(green_value)
                processed_signal = signal_processor.get_processed_signal()
                
                # 心拍数の計算
                if processed_signal is not None:
                    bpm = hr_calculator.calculate_heartrate(processed_signal)
                    
                    # 結果の表示
                    display.draw_landmarks(frame, cx, cy, bpm)

        # フレームの表示
        cv2.imshow('Hand rPPG Tool', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # リソースの解放
    camera.release()

if __name__ == "__main__":
    main()