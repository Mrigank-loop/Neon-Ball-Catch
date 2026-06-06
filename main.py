import cv2
import mediapipe as mp

cap = cv2.VideoCapture(0)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

PADDLE_W = 180
PADDLE_H = 20
PADDLE_Y = 600

while True:
    ret, frame = cap.read()

    if not ret:
        break

    frame = cv2.flip(frame, 1)

    h, w, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb)

    paddle_x = w // 2

    if results.multi_hand_landmarks:

        hand = results.multi_hand_landmarks[0]

        x = int(hand.landmark[8].x * w)

        paddle_x = x - PADDLE_W // 2

        cv2.circle(frame, (x, 100), 10, (0, 255, 0), -1)

    cv2.rectangle(
        frame,
        (paddle_x, PADDLE_Y),
        (paddle_x + PADDLE_W, PADDLE_Y + PADDLE_H),
        (255, 255, 0),
        -1
    )

    cv2.imshow("Neon Ball Catch", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
hands.close()
cv2.destroyAllWindows()