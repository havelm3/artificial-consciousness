import json
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest.mock import patch

from app import server


class SnapshotTest(unittest.TestCase):
    def test_payload_preserves_captured_sensor_values(self):
        state = server.BrainState()
        state.sensor("audio", {"rms": 0.25})
        captured = state.payload()
        state.sensor("audio", {"rms": 0.75})
        self.assertEqual(captured["sensors"]["audio"]["rms"], 0.25)

    def test_concurrent_snapshots_are_distinct_and_readable(self):
        state = server.BrainState()
        state.sensor("audio", {"rms": 0.5})
        with tempfile.TemporaryDirectory() as directory:
            with patch.object(server, "ROOT", Path(directory)):
                with ThreadPoolExecutor(max_workers=8) as executor:
                    paths = list(executor.map(lambda _: state.snapshot(), range(16)))
            self.assertEqual(len(set(paths)), 16)
            self.assertEqual(set(paths[0].parent.iterdir()), set(paths))
            for path in paths:
                data = json.loads(path.read_text(encoding="utf-8"))
                self.assertEqual(data["schema"], "amy-runtime-state-v1")
                self.assertEqual(data["sensors"]["audio"]["rms"], 0.5)
                self.assertFalse(data["hardware_output_enabled"])
