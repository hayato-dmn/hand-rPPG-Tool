from camera.capture import Camera
from detection.hand_detector import HandDetector
from processing.signal_processor import SignalProcessor
from processing.heartrate_calculator import HeartRateCalculator
import cv2

def main():
    # コンポーネントの初期化
    camera = Camera()
    hand_detector = HandDetector()
    signal_processor = SignalProcessor(buffer_size=150)  # 5秒分のデータ(30fps)
    hr_calculator = HeartRateCalculator(fps=30)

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
                # 特徴点の取得と描画
                landmarks_dict = hand_detector.get_landmark_coordinates(frame, hand_landmarks)
                hand_detector.draw_landmarks(frame, hand_landmarks)
                
                # 手のひらの中心からROIを取得
                palm_center = landmarks_dict['palm_center']
                roi_size = 30  # ROIのサイズ
                x, y = palm_center
                roi = frame[y-roi_size:y+roi_size, x-roi_size:x+roi_size]
                
                # ROIを可視化
                cv2.rectangle(frame, (x-roi_size, y-roi_size), 
                            (x+roi_size, y+roi_size), (0, 255, 0), 2)
                
                # 信号処理
                if roi is not None and roi.size > 0:
                    green_value = signal_processor.extract_green_channel(roi)
                    signal_processor.update_buffer(green_value)
                    processed_signal = signal_processor.get_processed_signal()
                    
                    # 心拍数の計算と表示
                    if processed_signal is not None:
                        bpm = hr_calculator.calculate_heartrate(processed_signal)
                        if bpm is not None:
                            cv2.putText(frame, f"Heart Rate: {int(bpm)} BPM", 
                                      (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 
                                      1, (0, 255, 0), 2)

        # フレームの表示
        cv2.imshow('Hand rPPG', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    camera.release()

if __name__ == "__main__":
    main()