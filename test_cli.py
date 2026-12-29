import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class MenuTests(unittest.TestCase):
    def setUp(self):
        # Work on a fresh copy so a test never reads or replaces local records.
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.script = shutil.copy(Path(__file__).with_name("student_record_unit1.py"), self.root)

    def run_menu(self, *answers):
        result = subprocess.run(
            [sys.executable, self.script],
            cwd=self.root,
            input="\n".join(answers) + "\n",
            text=True,
            capture_output=True,
            timeout=60,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def test_average_and_grade(self):
        output = self.run_menu("1", "101", "Demo", "CSE", "1", "90", "2",
                               "Python", "85", "Maths", "95", "4", "101", "5", "101", "6")
        self.assertIn("Average marks for Demo: 90.00", output)
        self.assertIn("Grade for Demo: A+", output)

    def test_duplicate_roll(self):
        output = self.run_menu("1", "101", "Demo", "CSE", "1", "90", "1",
                               "Python", "85", "1", "101", "6")
        self.assertIn("already exists", output)


if __name__ == "__main__":
    unittest.main()
