
"""
MKZ Trading Toolkit
Automated Unit Tests
Licensed under the MIT License.
"""

import unittest
import risk_calculator
import drawdown_tracker
import performance_analyser
import trading_journal
import main


class TestRiskCalculator(unittest.TestCase):

    def test_risk_amount(self):
        self.assertAlmostEqual(
            risk_calculator.calculate_risk(10000, 1),
            100
        )

    def test_position_size(self):
        self.assertAlmostEqual(
            risk_calculator.calculate_position_size(
                100, 5, 10
            ),
            2
        )

    def test_buy_risk_reward(self):
        self.assertAlmostEqual(
            risk_calculator.calculate_rr(100, 95, 115),
            3
        )

    def test_sell_risk_reward(self):
        self.assertAlmostEqual(
            risk_calculator.calculate_rr(100, 105, 85),
            3
        )

    def test_remaining_drawdown(self):
        self.assertEqual(
            risk_calculator.calculate_drawdown_remaining(
                10000, 9500
            ),
            500
        )


class TestDrawdownTracker(unittest.TestCase):

    def test_static_drawdown(self):
        result = drawdown_tracker.calculate_drawdown(
            10000, 10200, 10000, 10200, 5, 10
        )

        self.assertEqual(result["daily_floor"], 9500)
        self.assertEqual(result["overall_floor"], 9000)
        self.assertEqual(result["available_risk"], 700)

    def test_trailing_drawdown(self):
        result = drawdown_tracker.calculate_drawdown(
            10000, 10500, 10000, 11000, 5, 10, True
        )

        self.assertEqual(result["overall_floor"], 10000)
        self.assertEqual(result["available_risk"], 500)

    def test_daily_breach(self):
        result = drawdown_tracker.calculate_drawdown(
            10000, 9400, 10000, 10000, 5, 10
        )

        self.assertTrue(result["daily_breach"])
        self.assertEqual(result["available_risk"], 0)

    def test_overall_breach(self):
        result = drawdown_tracker.calculate_drawdown(
            10000, 8900, 9200, 10000, 5, 10
        )

        self.assertTrue(result["overall_breach"])


class TestPerformanceAnalyser(unittest.TestCase):

    def test_net_profit(self):
        result = performance_analyser.analyse_trades(
            [200, -100, 300, -100]
        )

        self.assertEqual(result["net_profit"], 300)
        self.assertEqual(result["win_rate"], 50)
        self.assertAlmostEqual(result["profit_factor"], 2.5)
        self.assertEqual(result["max_drawdown"], 100)
        self.assertEqual(result["expectancy"], 75)

    def test_breakeven(self):
        result = performance_analyser.analyse_trades(
            [100, 0, -50]
        )

        self.assertEqual(result["breakeven"], 1)

    def test_empty_trades(self):
        with self.assertRaises(ValueError):
            performance_analyser.analyse_trades([])


class TestApplication(unittest.TestCase):

    def test_modules(self):
        self.assertEqual(len(main.MODULES), 4)

    def test_journal_fields(self):
        self.assertIn("net_pnl", trading_journal.FIELDS)
        self.assertIn("instrument", trading_journal.FIELDS)


if __name__ == "__main__":
    unittest.main()
