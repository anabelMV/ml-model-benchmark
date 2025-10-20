import unittest
import numpy as np
from src.metrics_calculator import calculate_metrics

class TestMetrics(unittest.TestCase):
    
    def test_mae_calculation(self):
        y_true = [3, -0.5, 2, 7]
        y_pred = [2.5, 0.0, 2, 8]
        metrics = calculate_metrics(y_true, y_pred)
        self.assertAlmostEqual(metrics['MAE'], 0.5)
    
    def test_r2_perfect_fit(self):
        y_true = [1, 2, 3]
        y_pred = [1, 2, 3] 
        metrics = calculate_metrics(y_true, y_pred)
        self.assertEqual(metrics['R2'], 1.0)

if __name__ == '__main__':
    unittest.main()