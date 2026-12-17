import unittest
import numpy as np
from model import generator, simulate, example


class TestModel(unittest.TestCase):
    def test_mass_conservation(self):
        rates = {(0, 1): .6, (1, 0): .2, (1, 2): .1}
        a = generator(rates, [0]*4)
        result = simulate(a, [1, 0, 0, 0], [0, 1, 10])
        np.testing.assert_allclose(result.sum(axis=1), 1)
        self.assertTrue((result >= -1e-12).all())

    def test_independent_elimination(self):
        result = simulate(generator({}, [.5, 0, 0, 0]), [1, 0, 0, 0], [0, 2])
        np.testing.assert_allclose(result[:, 0], [1, np.exp(-1)])

    def test_example_decay(self):
        _, result = example()
        self.assertTrue((np.diff(result.sum(axis=1)) <= 1e-12).all())

    def test_invalid_rate(self):
        with self.assertRaises(ValueError):
            generator({(0, 1): -1}, [0]*4)


if __name__ == "__main__":
    unittest.main()
