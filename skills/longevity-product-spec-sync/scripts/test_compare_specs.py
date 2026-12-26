"""Exercise the installed CLI against synthetic data in an isolated directory."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

CLI = Path(__file__).with_name("compare_specs.py")
HEADER = "model,variant,field,value,unit,status\n"
WIDTH = "Box,standard,width,300,mm,confirmed\n"
DOOR = "Box,standard,hinge,left,-,provisional\n"


class TestCompare(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.file("source.csv", HEADER + WIDTH + DOOR)

    def file(self, name, content):
        (self.root / name).write_text(content, encoding="utf-8")

    def check_cli(self, code, *args):
        result = subprocess.run([sys.executable, "-B", str(CLI.resolve()), "source.csv", *args],
                                cwd=self.root, text=True, capture_output=True)
        self.assertEqual(code, result.returncode, result.stderr or result.stdout)
        if code == 2:
            self.assertEqual(result.stdout, "")
            self.assertTrue(result.stderr)
        else:
            return json.loads(result.stdout)

    def test_units_order_and_bom(self):
        self.file("a", "\ufeff" + HEADER + DOOR + WIDTH.replace("300,mm", "0.300,m"))
        self.file("b", HEADER + WIDTH.replace("300,mm", "30,cm") + DOOR)
        out = self.check_cli(0, "a", "b")
        self.assertEqual([x["differences"] for x in out["exports"]], [[], []])

    def test_variant_and_status(self):
        self.file("a", HEADER + WIDTH.replace("standard", "mini") + DOOR.replace("provisional", "confirmed"))
        diffs = self.check_cli(1, "a")["exports"][0]["differences"]
        self.assertEqual([x["kind"] for x in diffs], ["extra", "changed", "missing"])
        self.assertEqual(diffs[1]["field"], "hinge")

    def test_precision_text_and_units(self):
        for replacement in ("300." + "0" * 26 + "1,mm", "300,in", "301,mm"):
            self.file("a", HEADER + WIDTH.replace("300,mm", replacement) + DOOR.replace("left", "right"))
            self.assertEqual(len(self.check_cli(1, "a")["exports"][0]["differences"]), 2)

    def test_incomplete_is_not_a_pass(self):
        for contents in ("", HEADER, HEADER + WIDTH * 2, HEADER + "Box,standard\n",
                         HEADER + WIDTH.replace("300", "NaN"), HEADER + WIDTH.replace("300", "")):
            self.file("a", contents)
            self.check_cli(2, "a")
        self.check_cli(2, "missing")
        self.check_cli(2, "source.csv")

    def test_history_is_independent(self):
        self.file("a", HEADER + WIDTH + DOOR)
        self.file("before", "old price")
        self.file("after", "old price")
        self.check_cli(0, "a", "--frozen", "before", "after")
        self.file("after", "new price")
        out = self.check_cli(1, "a", "--frozen", "before", "after")
        self.assertFalse(out["frozen"][0]["unchanged"])
        self.assertEqual((self.root / "before").read_text(), "old price")
        self.check_cli(2, "a", "--frozen", "before", "before")


if __name__ == "__main__":
    unittest.main()
