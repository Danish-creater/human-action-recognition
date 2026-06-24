import cv2
from ultralytics import YOLO

model = YOLO("yolov8n.pt")
current_action = {"value": "Detecting"}

def generate_frames():
    global current_action

    cap = cv2.VideoCapture(0)

    prev_x = None
    prev_y = None

    while True:
        success, frame = cap.read()
        if not success:
            break

        results = model(frame)

        for r in results:
            for box in r.boxes:
                cls = int(box.cls[0])

                if cls == 0:  
                    x1, y1, x2, y2 = map(int, box.xyxy[0])

                    center_x = (x1 + x2) // 2
                    center_y = (y1 + y2) // 2
                    height = y2 - y1

                    action = "Detecting"

                    if prev_x is not None and prev_y is not None:
                        dx = abs(center_x - prev_x)
                        dy = abs(center_y - prev_y)
                        if dx > 25:
                            action = "Walking"
                        elif height < 0.9 * frame.shape[0]:
                            action = "Sitting"

                        else:
                            action = "Standing"

                    prev_x = center_x
                    prev_y = center_y
                    current_action["value"] = action

                    cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 0, 0), 2)
                    cv2.putText(frame, action, (x1, y1 - 10),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
    cap.release()