
# Assignment: Homework #8
# Description: Test cases for Ford-Fulkerson algorithms implemented by “Fat Pipes” and "Short Pipes" methods.
from hw8 import Max_Flow_Fat, Max_Flow_Short
import unittest

class Testing(unittest.TestCase):
    def test_example_Fat(self):
        # Canvas Examples
        g = (0, 3, [(0, 1, 1), (0, 2, 5), (1, 2, 1), (2, 3, 2), (1, 3, 6)])
        result = (3, [(0, 1, 1), (0, 2, 2), (1, 3, 1), (2, 3, 2)])
        self.assertEqual(Max_Flow_Fat(g), result)

        g = (0, 4, [(0, 1, 2), (0, 3, 6), (1, 2, 3), (1, 3, 8), (1, 4, 5), (2, 4, 7), (3, 4, 9)])
        result = (8, [(0, 1, 2), (0, 3, 6), (1, 4, 2), (3, 4, 6)])
        self.assertEqual(Max_Flow_Fat(g), result)

        # Textbook Examples
        g = (0, 5, [(0, 1, 16), (0, 2, 13), (1, 3, 12), (2, 1, 4), (3, 2, 9), (2, 4, 14), (4, 3, 7), (3, 5, 20), (4, 5, 4)])
        result = (23, [(0, 1, 12), (0, 2, 11), (1, 3, 12), (2, 4, 11), (3, 5, 19), (4, 3, 7), (4, 5, 4)])
        self.assertEqual(Max_Flow_Fat(g), result)

        g = (0, 3, [(0, 1, 1000000), (0, 2, 1000000), (1, 2, 1), (2, 3, 1000000), (1, 3, 1000000)])
        result = (2000000, [(0, 1, 1000000), (0, 2, 1000000), (1, 3, 1000000), (2, 3, 1000000)])
        self.assertEqual(Max_Flow_Fat(g), result)

    def test_example_Short(self):
        # Canvas Examples
        g = (0, 3, [(0, 1, 1), (0, 2, 5), (1, 2, 1), (2, 3, 2), (1, 3, 6)])
        result = (3, [(0, 1, 1), (0, 2, 2), (1, 3, 1), (2, 3, 2)])
        self.assertEqual(Max_Flow_Short(g), result)

        g = (0, 4, [(0, 1, 2), (0, 3, 6), (1, 2, 3), (1, 3, 8), (1, 4, 5), (2, 4, 7), (3, 4, 9)])
        result = (8, [(0, 1, 2), (0, 3, 6), (1, 4, 2), (3, 4, 6)])
        self.assertEqual(Max_Flow_Short(g), result)

        # Textbook Examples
        g = (0, 5, [(0, 1, 16), (0, 2, 13), (1, 3, 12), (2, 1, 4), (3, 2, 9), (2, 4, 14), (4, 3, 7), (3, 5, 20), (4, 5, 4)])
        result = (23, [(0, 1, 12), (0, 2, 11), (1, 3, 12), (2, 4, 11), (3, 5, 19), (4, 3, 7), (4, 5, 4)])
        self.assertEqual(Max_Flow_Short(g), result)

        g = (0, 3, [(0, 1, 1000000), (0, 2, 1000000), (1, 2, 1), (2, 3, 1000000), (1, 3, 1000000)])
        result = (2000000, [(0, 1, 1000000), (0, 2, 1000000), (1, 3, 1000000), (2, 3, 1000000)])
        self.assertEqual(Max_Flow_Short(g), result)

    def test_simple_graph_Fat(self):
        g = (0, 2, [(0, 1, 20), (1, 2, 15), (0, 2, 10)])
        result = (25, [(0, 1, 15), (0, 2, 10), (1, 2, 15)])
        self.assertEqual(Max_Flow_Fat(g), result)

        g = (0, 3, [(0, 1, 5), (0, 2, 5), (2, 3, 5), (1, 3, 5)])
        result = (10, [(0, 1, 5), (0, 2, 5), (1, 3, 5), (2, 3, 5)])
        self.assertEqual(Max_Flow_Fat(g), result)

        g = (0, 4, [(1, 3, 8), (0, 1, 15), (3, 4, 6), (0, 2, 5), (2, 4, 3)])
        result = (9, [(0, 1, 6), (0, 2, 3), (1, 3, 6), (2, 4, 3), (3, 4, 6)])
        self.assertEqual(Max_Flow_Fat(g), result)

    def test_simple_graph_Short(self):
        g = (0, 2, [(0, 1, 20), (1, 2, 15), (0, 2, 10)])
        result = (25, [(0, 1, 15), (0, 2, 10), (1, 2, 15)])
        self.assertEqual(Max_Flow_Short(g), result)

        g = (0, 3, [(0, 1, 5), (0, 2, 5), (2, 3, 5), (1, 3, 5)])
        result = (10, [(0, 1, 5), (0, 2, 5), (1, 3, 5), (2, 3, 5)])
        self.assertEqual(Max_Flow_Short(g), result)

        g = (0, 4, [(1, 3, 8), (0, 1, 15), (3, 4, 6), (0, 2, 5), (2, 4, 3)])
        result = (9, [(0, 1, 6), (0, 2, 3), (1, 3, 6), (2, 4, 3), (3, 4, 6)])
        self.assertEqual(Max_Flow_Short(g), result)

    def test_disconnected_graph_Fat(self):
        # Source and sink are disconnected
        g = (0, 2, [(0, 1, 3), (3, 4, 10), (2, 5, 3)])
        result = (0, [])
        self.assertEqual(Max_Flow_Fat(g), result)

        # Source and sink are connected
        g = (0, 2, [(0, 1, 10), (1, 2, 5), (3, 4, 5)])
        result = (5, [(0, 1, 5), (1, 2, 5)])
        self.assertEqual(Max_Flow_Fat(g), result)

    def test_disconnected_graph_Short(self):
        # Source and sink are disconnected
        g = (0, 2, [(0, 1, 3), (3, 4, 10), (2, 5, 3)])
        result = (0, [])
        self.assertEqual(Max_Flow_Short(g), result)

        # Source and sink are connected
        g = (0, 2, [(0, 1, 10), (1, 2, 5), (3, 4, 5)])
        result = (5, [(0, 1, 5), (1, 2, 5)])
        self.assertEqual(Max_Flow_Short(g), result)

    def test_zero_capacity_Fat(self):
        # The graph has an edge with zero capacity
        g = (0, 3, [(1, 3, 5), (0, 1, 0), (2, 3, 5), (0, 2, 5)])
        result = (5, [(0, 2, 5), (2, 3, 5)])
        self.assertEqual(Max_Flow_Fat(g), result)

        g = (0, 5, [(0, 1, 16), (0, 2, 0), (1, 3, 12), (2, 1, 4), (3, 2, 9), (2, 4, 0), (4, 3, 7), (3, 5, 20), (4, 5, 4)])
        result = (12, [(0, 1, 12), (1, 3, 12), (3, 5, 12)])
        self.assertEqual(Max_Flow_Fat(g), result)

    def test_zero_capacity_Short(self):
        # The graph has an edge with zero capacity
        g = (0, 3, [(1, 3, 5), (0, 1, 0), (2, 3, 5), (0, 2, 5)])
        result = (5, [(0, 2, 5), (2, 3, 5)])
        self.assertEqual(Max_Flow_Short(g), result)

        g = (0, 5, [(0, 1, 16), (0, 2, 0), (1, 3, 12), (2, 1, 4), (3, 2, 9), (2, 4, 0), (4, 3, 7), (3, 5, 20), (4, 5, 4)])
        result = (12, [(0, 1, 12), (1, 3, 12), (3, 5, 12)])
        self.assertEqual(Max_Flow_Short(g), result)

    def test_complex_graph_Fat(self):
        g = (0, 9, [(3, 5, 8), (2, 3, 10), (0, 1, 6), (3, 8, 6), (0, 6, 8), (7, 9, 8), (3, 7, 8), (1, 7, 6), (0, 4, 9), (6, 7, 8), (1, 4, 5), (1, 6, 9), (0, 5, 6), (1, 2, 9), (0, 7, 10), (5, 8, 8), (2, 9, 9), (1, 8, 10), (5, 9, 10), (7, 8, 9), (3, 4, 6), (0, 3, 7), (4, 6, 10), (2, 6, 10), (5, 6, 6), (6, 9, 6), (1, 9, 7), (2, 5, 9), (2, 7, 9), (1, 3, 5), (4, 5, 7), (0, 9, 9), (3, 9, 9), (6, 8, 10), (4, 9, 5)])
        result = (51, [(0, 1, 6), (0, 3, 7), (0, 4, 9), (0, 5, 6), (0, 6, 6), (0, 7, 8), (0, 9, 9), (1, 9, 6), (3, 9, 7), (4, 5, 4), (4, 9, 5), (5, 9, 10), (6, 9, 6), (7, 9, 8)])
        self.assertEqual(Max_Flow_Fat(g), result)

        g = (0, 6, [(0, 6, 5), (0, 2, 6), (5, 6, 7), (2, 4, 6), (0, 4, 9), (1, 5, 8), (3, 5, 10), (4, 6, 7), (3, 4, 9), (2, 3, 7), (3, 6, 9), (1, 4, 6), (1, 6, 5)])
        result = (18, [(0, 2, 6), (0, 4, 7), (0, 6, 5), (2, 3, 6), (3, 6, 6), (4, 6, 7)])
        self.assertEqual(Max_Flow_Fat(g), result)

        g = (0, 7, [(2, 4, 5), (0, 4, 8), (3, 7, 10), (6, 7, 6), (1, 3, 5), (3, 6, 9), (0, 5, 8), (4, 5, 6), (1, 2, 5), (0, 7, 10), (0, 3, 10), (2, 3, 6), (1, 7, 10), (5, 7, 10), (4, 6, 10), (2, 7, 9), (1, 6, 6), (2, 6, 8), (5, 6, 6), (0, 6, 6), (3, 5, 7), (3, 4, 8)])
        result = (36, [(0, 3, 10), (0, 4, 2), (0, 5, 8), (0, 6, 6), (0, 7, 10), (3, 7, 10), (4, 5, 2), (5, 7, 10), (6, 7, 6)])
        self.assertEqual(Max_Flow_Fat(g), result)

    def test_complex_graph_Short(self):
        g = (0, 9, [(3, 5, 8), (2, 3, 10), (0, 1, 6), (3, 8, 6), (0, 6, 8), (7, 9, 8), (3, 7, 8), (1, 7, 6), (0, 4, 9), (6, 7, 8), (1, 4, 5), (1, 6, 9), (0, 5, 6), (1, 2, 9), (0, 7, 10), (5, 8, 8), (2, 9, 9), (1, 8, 10), (5, 9, 10), (7, 8, 9), (3, 4, 6), (0, 3, 7), (4, 6, 10), (2, 6, 10), (5, 6, 6), (6, 9, 6), (1, 9, 7), (2, 5, 9), (2, 7, 9), (1, 3, 5), (4, 5, 7), (0, 9, 9), (3, 9, 9), (6, 8, 10), (4, 9, 5)])
        result = (51, [(0, 1, 6), (0, 3, 7), (0, 4, 9), (0, 5, 6), (0, 6, 6), (0, 7, 8), (0, 9, 9), (1, 9, 6), (3, 9, 7), (4, 5, 4), (4, 9, 5), (5, 9, 10), (6, 9, 6), (7, 9, 8)])
        self.assertEqual(Max_Flow_Short(g), result)

        g = (0, 6, [(0, 6, 5), (0, 2, 6), (5, 6, 7), (2, 4, 6), (0, 4, 9), (1, 5, 8), (3, 5, 10), (4, 6, 7), (3, 4, 9), (2, 3, 7), (3, 6, 9), (1, 4, 6), (1, 6, 5)])
        result = (18, [(0, 2, 6), (0, 4, 7), (0, 6, 5), (2, 3, 6), (3, 6, 6), (4, 6, 7)])
        self.assertEqual(Max_Flow_Short(g), result)

        g = (0, 7, [(2, 4, 5), (0, 4, 8), (3, 7, 10), (6, 7, 6), (1, 3, 5), (3, 6, 9), (0, 5, 8), (4, 5, 6), (1, 2, 5), (0, 7, 10), (0, 3, 10), (2, 3, 6), (1, 7, 10), (5, 7, 10), (4, 6, 10), (2, 7, 9), (1, 6, 6), (2, 6, 8), (5, 6, 6), (0, 6, 6), (3, 5, 7), (3, 4, 8)])
        result = (36, [(0, 3, 10), (0, 4, 2), (0, 5, 8), (0, 6, 6), (0, 7, 10), (3, 7, 10), (4, 5, 2), (5, 7, 10), (6, 7, 6)])
        self.assertEqual(Max_Flow_Short(g), result)




