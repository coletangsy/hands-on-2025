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


class RankingTests(unittest.TestCase):
    def test_model_reports(self):
        from unittest.mock import Mock

        import numpy as np
        from sklearn import metrics

        for path, count in [
            ("Trad_ML/CTR-prediction/ctr_prediction.ipynb", 2),
            ("Trad_ML/Fraud-detection/fraud_detection.ipynb", 3),
        ]:
            cells = code_cells(path)
            reports = [c for c in cells if "evaluation_summary(y_test" in c]
            self.assertEqual(len(reports), count)
            for scores, auc, ap in [([0.1, 0.4], 1.0, 1.0), ([0.4, 0.1], 0.0, 0.5)]:
                for index, report in enumerate(reports):
                    with self.subTest(path=path, report=index, scores=scores):
                        model = Mock()
                        scope = dict(vars(metrics), np=np, X_test=[[0], [1]], y_test=[0, 1])
                        if index == 2:
                            scope["iso_f"] = model
                            model.predict.return_value = np.array([1, 1])
                            model.decision_function.return_value = -np.array(scores)
                        else:
                            scope["rf"] = model
                            model.predict.return_value = np.array([0, 0])
                            model.predict_proba.return_value = np.column_stack(
                                (1 - np.array(scores), scores)
                            )
                        exec(next(c for c in cells if "def evaluation_summary(" in c), scope)
                        if index == 0:
                            exec(next(c for c in cells if "y_pred = rf.predict(" in c), scope)
                        output = io.StringIO()
                        with contextlib.redirect_stdout(output):
                            exec(report, scope)
                        self.assertEqual(output.getvalue().splitlines(), [
                            "Accuracy Score: 0.5", f"AUC Score: {auc}",
                            "f1 Score: 0.0", f"AP Score: {ap}",
                        ])
