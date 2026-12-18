import math
import unittest

import circle
import rectangle
import square
import triangle


class CircleTestCase(unittest.TestCase):
    def test_area(self):
        self.assertAlmostEqual(circle.area(3), 9 * math.pi)

    def test_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(3), 6 * math.pi)


class RectangleTestCase(unittest.TestCase):
    def test_area(self):
        self.assertEqual(rectangle.area(3, 4), 12)

    def test_zero_side_area(self):
        self.assertEqual(rectangle.area(10, 0), 0)

    def test_perimeter(self):
        self.assertEqual(rectangle.perimeter(3, 4), 14)


class SquareTestCase(unittest.TestCase):
    def test_area(self):
        self.assertEqual(square.area(5), 25)

    def test_perimeter(self):
        self.assertEqual(square.perimeter(5), 20)


class TriangleTestCase(unittest.TestCase):
    def test_area(self):
        self.assertEqual(triangle.area(3, 5), 7.5)

    def test_perimeter(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)
