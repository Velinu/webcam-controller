class SharedState:
    def __init__(self):
        self.last_gesture = ""
        self.hand_landmarks = []
        self.last_executed_gesture = ""
        self.last_action_time = 0.0

shared_state = SharedState()
