import unittest
from src.camera.capture import Camera
from src.camera.utils import adjust_settings

class TestCamera(unittest.TestCase):

    def setUp(self):
        self.camera = Camera()

    def test_camera_initialization(self):
        self.assertTrue(self.camera.is_initialized)

    def test_read_frame(self):
        frame = self.camera.read_frame()
        self.assertIsNotNone(frame)

    def test_adjust_settings(self):
        result = adjust_settings(self.camera, brightness=50, contrast=50)
        self.assertTrue(result)

    def tearDown(self):
        self.camera.release()

if __name__ == '__main__':
    unittest.main()