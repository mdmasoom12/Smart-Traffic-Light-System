import unittest

from traffic_system import AdaptiveSignalController, LaneManager


class LaneManagerTests(unittest.TestCase):
    def test_assigns_centres_to_expected_lanes(self):
        lanes = LaneManager(frame_width=1000, frame_height=600, num_lanes=4)
        self.assertEqual([lanes.get_lane(x) for x in (0, 249, 250, 500, 750, 999)],
                         [0, 0, 1, 2, 3, 3])

    def test_clamps_centres_to_frame(self):
        lanes = LaneManager(frame_width=100, frame_height=100, num_lanes=4)
        self.assertEqual(lanes.get_lane(-20), 0)
        self.assertEqual(lanes.get_lane(1000), 3)

    def test_rejects_invalid_lane_count(self):
        with self.assertRaises(ValueError):
            LaneManager(frame_width=100, frame_height=100, num_lanes=0)


class AdaptiveSignalControllerTests(unittest.TestCase):
    def test_green_duration_is_clamped(self):
        controller = AdaptiveSignalController(num_lanes=4, start_time=0)
        self.assertEqual(controller.compute_green_time(0), 20)
        self.assertEqual(controller.compute_green_time(1000), 60)

    def test_signal_uses_supplied_simulation_time(self):
        lanes = LaneManager(frame_width=400, frame_height=200, num_lanes=4)
        controller = AdaptiveSignalController(num_lanes=4, start_time=0)
        self.assertEqual(controller.update(lanes, now=0)["states"][0], "GREEN")
        self.assertEqual(controller.update(lanes, now=20)["states"][0], "YELLOW")
        state = controller.update(lanes, now=23)
        self.assertEqual(state["active_lane"], 1)
        self.assertEqual(state["states"][1], "GREEN")


if __name__ == "__main__":
    unittest.main()
