import subprocess
import sys
import unittest
from pathlib import Path

from greet import greet

SCRIPT = Path(__file__).with_name("greet.py")


class GreetTests(unittest.TestCase):
    def test_greets_the_given_name(self):
        self.assertEqual(greet("Ada"), "Hello, Ada!")

    def test_script_prints_default_greeting(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPT)],
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertEqual(result.stdout.strip(), "Hello, world!")


if __name__ == "__main__":
    unittest.main()
