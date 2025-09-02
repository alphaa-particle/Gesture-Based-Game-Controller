import cv2
import mediapipe as mp
import time
import pydirectinput
import subprocess

# ------------------------------
# Tekken path (change this if needed)
# ------------------------------
TEKKEN_PATH = r"E:/tekken.exe"

# Launch Tekken
print("Launching Tekken...")
subprocess.Popen(TEKKEN_PATH)
time.sleep(5)  # wait for game to load

# ------------------------------
# Key press functions
# ------------------------------
def press_key(key, duration=0.1):
    pydirectinput.keyDown(key)
    time.sleep(duration)
    pydirectinput.keyUp(key)

KEY_MAP = {
    "left": "left",
    "right": "right",
    "up": "up",
    "down": "down",
    "punch": "a",
    "kick": "s",
    "punch2": "x",
    "kick2": "z"
}

# ------------------------------
# Mediapipe setup
# ------------------------------
mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils
pose = mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5)

cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 320)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 240)

print("Starting camera... Press ESC to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = pose.process(frame_rgb)

    if results.pose_landmarks:
        mp_drawing.draw_landmarks(frame, results.pose_landmarks, mp_pose.POSE_CONNECTIONS)
        landmarks = results.pose_landmarks.landmark

        # Get important points
        nose = landmarks[mp_pose.PoseLandmark.NOSE]
        left_shoulder = landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER]
        right_shoulder = landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER]
        left_wrist = landmarks[mp_pose.PoseLandmark.LEFT_WRIST]
        right_wrist = landmarks[mp_pose.PoseLandmark.RIGHT_WRIST]
        left_hip = landmarks[mp_pose.PoseLandmark.LEFT_HIP]
        right_hip = landmarks[mp_pose.PoseLandmark.RIGHT_HIP]
        left_knee = landmarks[mp_pose.PoseLandmark.LEFT_KNEE]
        right_knee = landmarks[mp_pose.PoseLandmark.RIGHT_KNEE]
        left_ankle = landmarks[mp_pose.PoseLandmark.LEFT_ANKLE]
        right_ankle = landmarks[mp_pose.PoseLandmark.RIGHT_ANKLE]

        # Debug prints (optional, keep or comment out)
        print(f"NOSE: ({nose.x:.2f}, {nose.y:.2f})")
        # ... your other prints ...

        # Basic movements
        if nose.y > 0.75:  # crouch
            press_key(KEY_MAP["down"])

        elif nose.y < 0.20:  # jump
            press_key(KEY_MAP["up"])

        if nose.x < 0.30:
            press_key(KEY_MAP["left"])

        elif nose.x > 0.70:
            press_key(KEY_MAP["right"])
        
        if left_wrist.x == nose.y and right_wrist == nose.y:
            press_key(KEY_MAP["left"])
            
        if left_wrist.x < left_shoulder.x - 0.20:
            press_key(KEY_MAP["punch"])

            # Right punch (right wrist forward)
        elif right_wrist.x > left_shoulder.x + 0.20:
                press_key(KEY_MAP["punch2"])

        # Kick (s)
        elif left_wrist.y < left_shoulder.y - 0.15:
            press_key(KEY_MAP["kick"])

        # Kick2 (z)
        elif right_wrist.y < right_shoulder.y - 0.15:
            press_key(KEY_MAP["kick2"])

    cv2.imshow("Pose Controller", frame)
    if cv2.waitKey(1) & 0xFF == 27:  # ESC to quit
        break

cap.release()
cv2.destroyAllWindows()