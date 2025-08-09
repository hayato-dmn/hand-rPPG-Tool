import cv2

class Camera:
    def __init__(self, camera_id=0):
        self.cap = cv2.VideoCapture(camera_id)
        self.is_initialized = self.cap.isOpened()
        
    def read_frame(self):
        if not self.is_initialized:
            return None
        ret, frame = self.cap.read()
        if not ret:
            return None
        return frame
    
    def start_capture(self):
        while True:
            frame = self.read_frame()
            if frame is None:
                print("フレームを取得できません。")
                break
            
            # ここに画像処理と心拍計算のコードを追加
            
            cv2.imshow('Hand rPPG Tool', frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
                
    def release(self):
        self.cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    camera = Camera()
    if not camera.is_initialized:
        print("カメラを開けません。")
        exit()
    
    camera.start_capture()
    camera.release()