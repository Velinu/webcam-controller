import os
from dotenv import load_dotenv

load_dotenv(interpolate=False)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


class Settings:
    GESTURE_RECOGNIZER_TASK = os.getenv(
        "GESTURE_RECOGNIZER_TASK",
        os.path.join(BASE_DIR, "gesture_recognizer/models", "gesture_recognizer.task"),
    )