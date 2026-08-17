import math
import unittest

from modeling_solution import rmse, validate_dimensions


class CoreTests(unittest.TestCase):
    def test_rmse_known_value(self) -> None:
        self.assertTrue(math.isclose(rmse([1, 2, 3], [1, 2, 5]), math.sqrt(4 / 3)))

    def test_rmse_rejects_length_mismatch(self) -> None:
        with self.assertRaisesRegex(ValueError, "lengths differ"):
            rmse([1], [1, 2])

    def test_validate_dimensions_rejects_empty_rows(self) -> None:
        with self.assertRaisesRegex(ValueError, "no rows"):
            validate_dimensions(0, 3)


if __name__ == "__main__":
    unittest.main()
