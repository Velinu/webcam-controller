import cv2
import mediapipe as mp
import time

from gesture_recognizer import gesture_recognizer
from shared_state import shared_state

HAND_CONNECTIONS = [
    (0, 1), (1, 2), (2, 3), (3, 4),
    (0, 5), (5, 6), (6, 7), (7, 8),
    (0, 9), (9, 10), (10, 11), (11, 12),
    (0, 13), (13, 14), (14, 15), (15, 16),
    (0, 17), (17, 18), (18, 19), (19, 20),
    (5, 9), (9, 13), (13, 17),
]

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Erro: não foi possível acessar a webcam.")
    exit(1)

print("Webcam iniciada. Pressione 'q' para sair.")

while True:
    ret, frame = cap.read()

    if not ret:
        print("Erro ao capturar frame.")
        break

    timestamp = int(time.time() * 1000)
    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
    gesture_recognizer.recognizer.recognize_async(mp_image, timestamp)

    h, w = frame.shape[:2]
    for hand in shared_state.hand_landmarks:
        pts = [(int(lm.x * w), int(lm.y * h)) for lm in hand]
        for a, b in HAND_CONNECTIONS:
            cv2.line(frame, pts[a], pts[b], (255, 0, 0), 2)
        for x, y in pts:
            cv2.circle(frame, (x, y), 4, (0, 255, 0), -1)

    if shared_state.last_gesture:
        cv2.putText(frame, shared_state.last_gesture, (10, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 2)

    cv2.putText(frame, "Press 'q' to exit", (10, h - 15),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)

    cv2.imshow("Gesture Control", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
