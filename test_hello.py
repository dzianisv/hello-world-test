import unittest
import subprocess

class TestHello(unittest.TestCase):
    def test_output(self):
        result = subprocess.run([
            'python', 'hello.py'
        ], capture_output=True, text=True)
        self.assertEqual(result.stdout, "Hello, world!\n")

if __name__ == "__main__":
    unittest.main()
