import tempfile
import unittest
import zipfile
from pathlib import Path

from batch_unzipper import unzip_files, _is_safe_member


class BatchUnzipperTests(unittest.TestCase):
    def test_extracts_archive_into_named_folder(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            archive = root / "sample.zip"
            with zipfile.ZipFile(archive, "w") as zf:
                zf.writestr("hello.txt", "hello world")

            results = unzip_files([archive])
            self.assertTrue(results[0][1].startswith("Extracted to:"))
            self.assertEqual((root / "sample" / "hello.txt").read_text(), "hello world")

    def test_reports_invalid_zip(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            archive = Path(temp_dir) / "not-a-zip.zip"
            archive.write_text("not a zip")
            results = unzip_files([archive])
            self.assertTrue(results[0][1].startswith("Failed:"))

    def test_rejects_path_traversal_member(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            archive = root / "unsafe.zip"
            with zipfile.ZipFile(archive, "w") as zf:
                zf.writestr("../outside.txt", "should not be extracted")

            results = unzip_files([archive])
            self.assertTrue(results[0][1].startswith("Failed:"))
            self.assertFalse((root / "outside.txt").exists())

    def test_safe_member_check(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            destination = Path(temp_dir) / "output"
            self.assertTrue(_is_safe_member(destination, "folder/file.txt"))
            self.assertFalse(_is_safe_member(destination, "../escape.txt"))


if __name__ == "__main__":
    unittest.main()
