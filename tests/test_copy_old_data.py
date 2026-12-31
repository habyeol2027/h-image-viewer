"""Settings and OCR data of the earlier name are copied once. INI files and a temporary folder
stand in for the registry and %LOCALAPPDATA%.  Run: python -m unittest discover tests"""
import os
import sys
import tempfile
import unittest
from unittest import mock

from PySide6.QtCore import QByteArray, QSettings

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import h_image_viewer as viewer  # noqa: E402


class CopyOldData(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = tmp.name
        for name, new in (("QSettings", self.settings),
                          ("app_data_dir", lambda org=viewer.ORG_NAME: os.path.join(self.dir, org))):
            patch = mock.patch.object(viewer, name, new)
            patch.start()
            self.addCleanup(patch.stop)
        self.old = self.settings(viewer.OLD_ORG_NAME, viewer.OLD_ORG_NAME)
        self.new = self.settings(viewer.ORG_NAME, viewer.ORG_NAME)

    def settings(self, org, _app):
        return QSettings(os.path.join(self.dir, org + ".ini"), QSettings.Format.IniFormat)

    def test_copied_once_and_old_kept(self):
        self.old.setValue("language", "de")
        self.old.setValue("geometry", QByteArray(b"\x01\x00\xff"))
        self.old.setValue("slide_seconds", 7)
        self.new.setValue("slide_seconds", 3)        # already set under the new name: wins
        data = os.path.join(self.dir, viewer.OLD_ORG_NAME, "tessdata")
        os.makedirs(data)
        with open(os.path.join(data, "mon.traineddata"), "wb") as f:
            f.write(b"x")
        viewer.copy_old_data()
        self.assertEqual(self.new.value("language"), "de")
        self.assertEqual(self.new.value("geometry"), QByteArray(b"\x01\x00\xff"))
        self.assertEqual(int(self.new.value("slide_seconds")), 3)
        self.assertEqual(self.old.value("language"), "de")
        self.assertTrue(os.path.isfile(os.path.join(viewer.ocr_data_dir(), "mon.traineddata")))
        self.new.remove("language")
        viewer.copy_old_data()                       # the second start copies nothing
        self.assertFalse(self.new.contains("language"))

    def test_nothing_to_copy(self):
        viewer.copy_old_data()
        self.assertEqual(self.new.allKeys(), ["old_data_copied"])
        self.assertFalse(os.path.exists(viewer.ocr_data_dir()))


if __name__ == "__main__":
    unittest.main()
