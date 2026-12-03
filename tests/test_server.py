from __future__ import annotations

import json
import threading
import unittest
import urllib.request
from http.server import ThreadingHTTPServer

from app.server import Handler
from app.replay_robotics import replay


class ServerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls) -> None:
        cls.server.shutdown()
        cls.server.server_close()

    def test_index_and_state(self) -> None:
        with urllib.request.urlopen(self.base + "/") as response:
            page = response.read().decode("utf-8")
        self.assertIn("Amy — Cognia laboratoř", page)
        with urllib.request.urlopen(self.base + "/api/state") as response:
            state = json.load(response)
        self.assertEqual("amy-runtime-state-v1", state["schema"])
        self.assertFalse(state["hardware_output_enabled"])

    def test_chemistry_is_clamped(self) -> None:
        request = urllib.request.Request(
            self.base + "/api/chemistry",
            data=json.dumps({"chemical": "cortisol", "operation": "impulse", "value": 10}).encode(),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(request) as response:
            self.assertTrue(json.load(response)["ok"])
        with urllib.request.urlopen(self.base + "/api/state") as response:
            state = json.load(response)
        self.assertLessEqual(state["chemistry"]["cortisol"], 1.0)

    def test_vision_derives_opponent_channels(self) -> None:
        request = urllib.request.Request(
            self.base + "/api/sensor/vision",
            data=json.dumps({"r": 0.9, "g": 0.2, "b": 0.1, "motion": 0.3}).encode(),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(request):
            pass
        with urllib.request.urlopen(self.base + "/api/state") as response:
            vision = json.load(response)["sensors"]["vision"]
        self.assertAlmostEqual(0.7, vision["red_green"])
        self.assertAlmostEqual(-0.45, vision["blue_yellow"])
        self.assertAlmostEqual(0.3416, vision["luminance"], places=4)

    def test_action_rejection_is_visible_in_console_state(self) -> None:
        scenario = {"human_risk": True, "inaction_risk": False, "human_command": True}
        request = urllib.request.Request(
            self.base + "/api/action",
            data=json.dumps({"type": "MOVE", "simulation": scenario}).encode(),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(request) as response:
            action = json.load(response)["action"]
        self.assertEqual((action["type"], action["law"]), ("STOP", 1))
        self.assertTrue(action["warn"])
        self.assertFalse(action["executed"])

        with urllib.request.urlopen(self.base + "/api/state") as response:
            state = json.load(response)
        event = next(event for event in state["events"] if event["source"] == "ACTION")
        self.assertIn(action["reason"], event["message"])
        self.assertEqual(event["data"]["scenario"], scenario)
        self.assertEqual(event["data"]["decision"], "STOP")
        self.assertEqual(replay(state), 1)
        event["data"]["decision"] = "MOVE"
        with self.assertRaises(ValueError):
            replay(state)

    def test_simulation_does_not_replace_runtime_action(self) -> None:
        request = urllib.request.Request(
            self.base + "/api/action",
            data=json.dumps({
                "type": "MOVE",
                "simulation": {"human_risk": False, "inaction_risk": False, "human_command": True},
            }).encode(),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(request) as response:
            simulated = json.load(response)["action"]
        with urllib.request.urlopen(self.base + "/api/state") as response:
            state = json.load(response)
        self.assertEqual(simulated["type"], "MOVE")
        self.assertEqual(state["simulation_action"], simulated)
        self.assertEqual(state["action"]["type"], "STOP")


if __name__ == "__main__":
    unittest.main()

