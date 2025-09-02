import math

def detect_action(pose_landmarks):
    if not pose_landmarks:
        return None

    # Example: Hands above head = Jump
    left_hand_y = pose_landmarks[30].y
    right_hand_y = pose_landmarks[30].y
    head_y = pose_landmarks[0].y

    if left_hand_y < head_y and right_hand_y < head_y:
        return "up"
    
    # Example: Leaning left/right
    left_shoulder_x = pose_landmarks[20].x
    right_shoulder_x = pose_landmarks[20].x
    hip_center_x = (pose_landmarks[23].x + pose_landmarks[24].x) / 2

    if left_shoulder_x < hip_center_x - 0.05:
        return "left"
    elif right_shoulder_x > hip_center_x + 0.05:
        return "right"

    # Example: Left hand forward = Punch
    if pose_landmarks[15].x < pose_landmarks[11].x - 0.1:
        return "punch"

    # Example: Right hand forward = Kick
    if pose_landmarks[16].x > pose_landmarks[12].x + 0.1:
        return "kick"

    return None







