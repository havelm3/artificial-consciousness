import unittest

from app.robotics import evaluate


class RoboticsTest(unittest.TestCase):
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
