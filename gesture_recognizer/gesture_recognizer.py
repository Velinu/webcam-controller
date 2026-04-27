import time
import threading
import mediapipe as mp

from actions.test import open_firefox, change_workspace, kill_firefox, change_workspace2
from settings import Settings
from shared_state import shared_state

BaseOptions = mp.tasks.BaseOptions
GestureRecognizer = mp.tasks.vision.GestureRecognizer
GestureRecognizerOptions = mp.tasks.vision.GestureRecognizerOptions
GestureRecognizerResult = mp.tasks.vision.GestureRecognizerResult
VisionRunningMode = mp.tasks.vision.RunningMode

COOLDOWN = 0.30

GESTURE_ACTIONS = {
    "Thumb_Up": open_firefox,
    "Thumb_Down": kill_firefox,
    "Pointing_Up": change_workspace,
    "Victory": change_workspace2,
}


def print_result(result: GestureRecognizerResult, output_image: mp.Image, timestamp_ms: int):
    shared_state.hand_landmarks = result.hand_landmarks
    if not result.gestures:
        shared_state.last_gesture = ""
        shared_state.last_executed_gesture = ""
        return

    gesture = result.gestures[0][0].category_name
    shared_state.last_gesture = gesture

    now = time.monotonic()
    same_gesture = gesture == shared_state.last_executed_gesture
    cooldown_elapsed = (now - shared_state.last_action_time) >= COOLDOWN

    if not same_gesture and cooldown_elapsed and gesture in GESTURE_ACTIONS:
        shared_state.last_executed_gesture = gesture
        shared_state.last_action_time = now
        threading.Thread(target=GESTURE_ACTIONS[gesture], daemon=True).start()





options = GestureRecognizerOptions(
    base_options=BaseOptions(model_asset_path=Settings.GESTURE_RECOGNIZER_TASK),
    running_mode=VisionRunningMode.LIVE_STREAM,
    result_callback=print_result,
    num_hands=2)

recognizer = GestureRecognizer.create_from_options(options)
