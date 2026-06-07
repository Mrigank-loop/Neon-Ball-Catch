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
PADDLE_Y = 400

ball_x = 300
ball_y = 100
ball_dx = 5
ball_dy = 5

score = 0
game_over = False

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

    if not game_over:

        ball_x += ball_dx
        ball_y += ball_dy

        if ball_x <= 20 or ball_x >= w - 20:
            ball_dx *= -1

        if ball_y <= 20:
            ball_dy *= -1

        if (
            ball_y + 20 >= PADDLE_Y
            and ball_y - 20 <= PADDLE_Y + PADDLE_H
            and paddle_x <= ball_x <= paddle_x + PADDLE_W
        ):
            ball_dy = -abs(ball_dy)
            score += 1

        if ball_y > h:
            game_over = True

    cv2.circle(
        frame,
        (int(ball_x), int(ball_y)),
        20,
        (0, 255, 255),
        -1
    )

    cv2.putText(
        frame,
        f"Score: {score}",
        (20, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2
    )

    if game_over:
        cv2.putText(
            frame,
            "GAME OVER - Press R",
            (50, 250),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            3
        )

    cv2.imshow("Neon Ball Catch", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('r'):
        score = 0
        game_over = False

        ball_x = 300
        ball_y = 100

        ball_dx = 5
        ball_dy = 5

    if key == 27:
        break

cap.release()
hands.close()
cv2.destroyAllWindows()