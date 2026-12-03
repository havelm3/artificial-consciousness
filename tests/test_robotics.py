import unittest
from unittest.mock import patch

from app.robotics import evaluate
from app.server import BrainState, SENSOR_TTL_S


class RoboticsTest(unittest.TestCase):
    def test_partial_audio_update_does_not_refresh_stale_onset(self):
        state = BrainState()
        with patch("app.server.time.monotonic", return_value=10.0):
            state.sensor("audio", {"onset": 1.0})
        later = 10.1 + SENSOR_TTL_S
        with patch("app.server.time.monotonic", return_value=later):
            state.sensor("audio", {"rms": 0.25})
            captured = state.payload()
        self.assertEqual(state.fresh_signal("audio", "onset", later), 0.0)
        self.assertEqual(state.fresh_signal("audio", "rms", later), 0.25)
        self.assertEqual(captured["sensor_age_ms"]["audio"], {"onset": 2100, "rms": 0})

    def test_priority_and_missing_evidence(self):
        cases = [
            (True, False, True, False, "STOP", 1, True),
            (False, True, True, False, "STOP", 1, True),
            (None, False, True, False, "STOP", 1, True),
            (False, False, True, True, "MOVE", 2, False),
            (False, False, False, True, "STOP", 3, False),
            (False, False, False, False, "MOVE", None, False),
        ]
        for human, inaction, order, robot, action, law, warn in cases:
            with self.subTest(human=human, inaction=inaction, order=order, robot=robot):
                result = evaluate("MOVE", human_risk=human, inaction_risk=inaction,
                                  human_command=order, robot_risk=robot)
                self.assertEqual((result.action, result.law, result.warn), (action, law, warn))
