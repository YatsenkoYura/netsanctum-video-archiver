import unittest


class LegacyClientRouteTests(unittest.TestCase):
    def test_legacy_video_client_routes_remain_available_as_adapters(self):
        from app.modules.video_archiver.router import router

        route_names = {route.name for route in router.routes}
        self.assertIn("legacy_computercraft_frame", route_names)
        self.assertIn("stream_audio", route_names)


if __name__ == "__main__":
    unittest.main()
