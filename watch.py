from flask import Flask, Response
from picamera2 import Picamera2
from libcamera import controls
import cv2
import time

# ==========================================
# 通知設定區
# ==========================================
COOLDOWN_SECONDS = 10     # 觸發通知的冷卻時間(秒)
last_alert_time = 0       # 記錄上次發送通知的時間

def send_notification():
    """發送通知的專屬函式（僅在終端機顯示）"""
    # \033[91m 和 \033[0m 是讓終端機文字變紅色的控制碼，方便辨識
    print("\033[91m🚨 警報：偵測到畫面有物體移動！\033[0m")

# ==========================================
# 伺服器與相機初始化
# ==========================================
app = Flask(__name__)
picam2 = Picamera2()
config = picam2.create_preview_configuration(main={"size": (640, 480)})
picam2.configure(config)

try:
    picam2.set_controls({"AwbMode": controls.AwbModeEnum.Auto})
except Exception as e:
    pass

picam2.start()

def generate_frames():
    global last_alert_time
    avg_frame = None
    
    while True:
        frame = picam2.capture_array()
        frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
        
        # ==========================================
        # 移動偵測邏輯開始
        # ==========================================
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        gray = cv2.GaussianBlur(gray, (21, 21), 0)

        if avg_frame is None:
            avg_frame = gray.copy().astype("float")
            continue

        cv2.accumulateWeighted(gray, avg_frame, 0.5)
        frameDelta = cv2.absdiff(gray, cv2.convertScaleAbs(avg_frame))
        
        thresh = cv2.threshold(frameDelta, 25, 255, cv2.THRESH_BINARY)[1]
        thresh = cv2.dilate(thresh, None, iterations=2)
        
        contours, _ = cv2.findContours(thresh.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        motion_detected = False
        
        for c in contours:
            if cv2.contourArea(c) < 3000:
                continue

            (x, y, w, h) = cv2.boundingRect(c)
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            motion_detected = True

        # 觸發通知與冷卻時間判斷
        current_time = time.time()
        if motion_detected and (current_time - last_alert_time > COOLDOWN_SECONDS):
            send_notification()
            last_alert_time = current_time
            
        # ==========================================
        
        ret, buffer = cv2.imencode('.jpg', frame)
        if not ret:
            continue
            
        frame_bytes = buffer.tobytes()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

@app.route('/')
def video_feed():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == '__main__':
    print("=======================================")
    print("🎥 防盜監視伺服器 (本機版) 已啟動！")
    print("請打開瀏覽器，輸入: http://<樹莓派IP>:5000")
    print("等待畫面穩定中... (請先讓畫面淨空 2~3 秒)")
    print("=======================================")
    app.run(host='0.0.0.0', port=5000, threaded=True)