import cv2
import mediapipe as mp

mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils
pose = mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5)

cap = cv2.VideoCapture(0)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
#  FLIP MESSES WITH THE LABELS OF THE LIMBS -> IF FLIPPED HTINKS LEF TIS RIGHT AND RIGHT IS LEFT AND WOULD
#  HAVE TO CAHGNE THE RIGHT WRITE TO BE LEST, IT'S A HEADACHE, RATHER LEAVE AS UNFLIPPED
    # frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = pose.process(rgb)

    if results.pose_landmarks:
        mp_drawing.draw_landmarks(frame, results.pose_landmarks, mp_pose.POSE_CONNECTIONS)

        h, w, _ = frame.shape
        landmarks = results.pose_landmarks.landmark

        right_wrist = landmarks[mp_pose.PoseLandmark.RIGHT_WRIST.value]
        right_shoulder = landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER.value]

        left_wrist = landmarks[mp_pose.PoseLandmark.LEFT_WRIST.value]
        left_sholder = landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER.value]

        right_wrist_y = int(right_wrist.y * h)
        left_wrist_y = int(left_wrist.y * h)
        right_shoulder_y = int(right_shoulder.y * h)
        left_sholder_y = int(left_sholder.y * h)

        if right_wrist_y < right_shoulder_y and left_wrist_y < left_sholder_y:
            cv2.putText(frame, "Both hands raised", (50, 100),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
            print("➡️ Action Triggered: Both hands raised")

        elif right_wrist_y < right_shoulder_y:
            cv2.putText(frame, "Right hand has been raised", (50, 150),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            print("➡️ Action Triggered: Right hand raised")

        elif left_wrist_y < left_sholder_y:
            cv2.putText(frame, "Left hand has been raised", (50, 200),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
            print("➡️ Action Triggered: Left hand raised")


    

    cv2.imshow("Gesture Control", frame)

    if cv2.waitKey(10) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
