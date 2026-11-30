import os
import unittest

from image_paths import safe_image_filename


class SafeImageFilenameTests(unittest.TestCase):
    def test_preserves_simple_names(self):
        self.assertEqual(safe_image_filename("body_color"), "body_color.png")

    def test_removes_posix_and_windows_path_separators(self):
        for name in ("../../outside", r"..\..\outside", r"C:\Users\Jay\image"):
            with self.subTest(name=name):
                filename = safe_image_filename(name)
                self.assertNotIn("/", filename)
                self.assertNotIn("\\", filename)
                output_path = os.path.abspath(os.path.join("output", "images", filename))
                self.assertEqual(os.path.commonpath((os.path.abspath("output/images"), output_path)),
                                 os.path.abspath("output/images"))

    def test_sanitized_names_do_not_collide(self):
        self.assertNotEqual(safe_image_filename("image/name"), safe_image_filename("image?name"))

    def test_handles_empty_and_windows_reserved_names(self):
        self.assertTrue(safe_image_filename("...").endswith(".png"))
        self.assertTrue(safe_image_filename("NUL").startswith("_NUL-"))


if __name__ == "__main__":
    unittest.main()
