"""Run selected exercise cells without a kernel or source datasets."""

import contextlib
import io
import json
import unittest
from pathlib import Path


def code_cells(path):
    notebook = json.loads(Path(path).read_text(encoding="utf-8"))
    return ["".join(c["source"]) for c in notebook["cells"] if c["cell_type"] == "code"]


class MovingAverageTests(unittest.TestCase):
    def test_windows(self):
        cells = code_cells("Code_Practice/DS_Coding_Test_Prep.ipynb")
        scope = {}
        with contextlib.redirect_stdout(io.StringIO()):
            exec(next(c for c in cells if "def moving_average(" in c), scope)
        average = scope["moving_average"]
        for values, k, expected in [
            ([2, 4], 1, [2, 4]),
            ([2, 4], 2, [3]),
            ([2, 4], 3, []),
            ([], 3, []),
            ([1, 2, 3, 4, 5, 6, 7], 3, [2, 3, 4, 5, 6]),
        ]:
            with self.subTest(values=values, k=k):
                self.assertEqual(average(values, k), expected)
        for k in (0, -1):
            with self.subTest(k=k), self.assertRaises(ValueError):
                average([2, 4], k)
