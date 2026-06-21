import unittest

from expense_tracker import calculate_total, group_by_category


class ExpenseTrackerTests(unittest.TestCase):
    def test_calculate_total(self):
        expenses = [
            {"amount": 10.50},
            {"amount": 4.25},
            {"amount": 1.25},
        ]

        self.assertEqual(calculate_total(expenses), 16.00)

    def test_group_by_category(self):
        expenses = [
            {"category": "food", "amount": 12.00},
            {"category": "Food", "amount": 8.00},
            {"category": "travel", "amount": 5.50},
        ]

        self.assertEqual(
            group_by_category(expenses),
            {
                "Food": 20.00,
                "Travel": 5.50,
            },
        )


if __name__ == "__main__":
    unittest.main()

