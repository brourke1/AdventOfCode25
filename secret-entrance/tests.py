import main
import unittest


class TestSecretEntrance(unittest.TestCase):
    def test_zeros(self):
        zeros = main.zeroesCrossed(50, -68)
        self.assertEqual(zeros, 1)

        zeros = main.zeroesCrossed(82, -30)
        self.assertEqual(zeros, 0)

        zeros = main.zeroesCrossed(52, 48)
        self.assertEqual(zeros, 1)

        zeros = main.zeroesCrossed(0, -5)
        self.assertEqual(zeros, 0)

        zeros = main.zeroesCrossed(55, -55)
        self.assertEqual(zeros, 1)

        zeros = main.zeroesCrossed(0, -1)
        self.assertEqual(zeros, 0)

        zeros = main.zeroesCrossed(99, -99)
        self.assertEqual(zeros, 1)

        zeros = main.zeroesCrossed(0, 14)
        self.assertEqual(zeros, 0)

        zeros = main.zeroesCrossed(14, -190)
        self.assertEqual(zeros, 2)

        zeros = main.zeroesCrossed(56, -800)
        self.assertEqual(zeros, 8)

        zeros = main.zeroesCrossed(0, -297)
        self.assertEqual(zeros, 2)

if __name__ == '__main__':
    unittest.main()