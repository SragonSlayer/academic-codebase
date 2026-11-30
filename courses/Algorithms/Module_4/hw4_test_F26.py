
# Description: Test cases for the ShortestPath function.
import unittest
import numpy as np
from hw4 import ShortestPath

class Testing(unittest.TestCase):
    def test_invalid_inputs(self):
        # When the goal is invalid
        initial_states = [[1, 2, 3, 4, 5, 6, 8, 7, 0]]
        goal_state = [0]
        self.assertEqual([None], ShortestPath(goal_state, initial_states))

        initial_states = [[1, 2, 3, 4, 5, 6, 8, 7, 0], [1, 2, 3, 8, 0, 4, 7, 6, 5], [1, 2, 3, 8, 0, 4, 7, 6, 5]]
        goal_state = [range(8)]
        self.assertEqual([None, None, None], ShortestPath(goal_state, initial_states))
        goal_state = [range(1, 10)]
        self.assertEqual([None, None, None], ShortestPath(goal_state, initial_states))
        goal_state = []
        self.assertEqual([None, None, None], ShortestPath(goal_state, initial_states))

        # Empty initial state
        initial_states = []
        self.assertEqual([], ShortestPath(goal_state, initial_states))

        # When initial states are invalid
        initial_states = [[1, 2, 3]]
        goal_state = [1, 2, 3, 4, 5, 6, 8, 7, 0]
        self.assertEqual([None], ShortestPath(goal_state, initial_states))

        initial_states = [[] for i in range(5)]
        goal_state = [1, 2, 3, 4, 5, 6, 8, 7, 0]
        self.assertEqual([None for i in range(5)], ShortestPath(goal_state, initial_states))

        initial_states = [[1, 2, 3, 4, 5, 6, 8, 7, 9],
                          [1, 2, 3, 8, 0, 4, 7, 6, 3],
                          [1, 2, 3, 8, 0, 4, 7, 6, 5, 0],
                          [2, 2, 3, 8, 0, 4, 7, 6]]
        goal_state = [1, 2, 3, 4, 5, 6, 8, 7, 0]
        self.assertEqual([None, None, None, None], ShortestPath(goal_state, initial_states))

    def test_same_init_goal(self):
        # One initial state = goal
        initial_states = [[i for i in range(9)]]
        goal_state = [i for i in range(9)]
        self.assertEqual([0], ShortestPath(goal_state, initial_states))

        # Multiple initial state = goal
        initial_states = [[i for i in range(9)] for i in range(np.random.choice(range(1, 10)))]
        self.assertEqual([0 for i in range(len(initial_states))], ShortestPath(goal_state, initial_states))

        initial_states = [[1, 3, 5, 7, 2, 4, 6, 8, 0] for i in range(np.random.choice(range(1, 10)))]
        goal_state = [1, 3, 5, 7, 2, 4, 6, 8, 0]
        self.assertEqual([0 for i in range(len(initial_states))], ShortestPath(goal_state, initial_states))

    def test_unsolvable(self):
        # When the 8-puzzles are unsolvable
        initial_states = [[8, 1, 2, 0, 4, 3, 7, 6, 5]]
        goal_state = [4, 1, 3, 7, 2, 5, 8, 0, 6]
        self.assertEqual([None], ShortestPath(goal_state, initial_states))

        initial_states = [[4, 5, 3, 0, 6, 1, 7, 2, 8]]
        goal_state = [3, 4, 2, 0, 6, 7, 1, 8, 5]
        self.assertEqual([None], ShortestPath(goal_state, initial_states))

        initial_states = [[1, 2, 3, 4, 5, 6, 7, 8, 0],
                          [1, 2, 3, 4, 5, 6, 7, 8, 0],
                          [1, 2, 3, 4, 5, 6, 7, 8, 0]]
        goal_state = [2, 8, 1, 4, 6, 3, 0, 7, 5]
        self.assertEqual([None, None, None], ShortestPath(goal_state, initial_states))

        initial_states = [[3, 2, 1, 0, 4, 5, 6, 7, 8],
                          [1, 2, 3, 4, 5, 6, 8, 7, 0],
                          [1, 2, 3, 4, 5, 6, 8, 0, 7]]
        goal_state = [1, 2, 3, 4, 5, 6, 7, 8, 0]
        self.assertEqual([None, None, None], ShortestPath(goal_state, initial_states))

    def test_valid_invalid_mix(self):
        initial_states = [[3, 2, 1, 0, 4, 5, 6, 7, 8],
                          [0, 1, 2, 3, 4, 5, 6, 7, 8],
                          [1, 2, 3, 4, 5, 6, 7, 8, 9],
                          [],
                          [0, 1, 2, 3, 4, 5, 6, 7, 8],
                          [3, 4, 5],
                          [1, 2, 3, 4, 5, 6, 7, 8, 0],
                          [1, 2, 3, 4, 5, 6, 7, 8, 0],
                          [3, 2, 1, 0, 4, 5, 6, 7, 8],
                          [3, 2, 1, 0, 4, 5, 6, 7, 8],
                          [1, 2, 3, 4, 5, 6, 7, 8, 0]]
        goal_state = [1, 2, 3, 4, 5, 6, 7, 8, 0]
        self.assertEqual([None, 22, None, None, 22, None, 0, 0, None, None, 0], ShortestPath(goal_state, initial_states))

    def test_small_dist(self):
        # Shortest solution has a length of 1
        initial_states = [[8, 0, 1, 3, 4, 5, 2, 6, 7],
                          [8, 0, 1, 3, 4, 5, 2, 6, 7],
                          [0, 8, 1, 3, 4, 5, 2, 6, 7],
                          [8, 1, 0, 3, 4, 5, 2, 6, 7],
                          [8, 4, 1, 3, 0, 5, 2, 6, 7]]
        goal_state = [8, 0, 1, 3, 4, 5, 2, 6, 7]
        self.assertEqual([0, 0, 1, 1, 1], ShortestPath(goal_state, initial_states))

        # Shortest solution has a length >= 2
        initial_states = [[0, 2, 5, 6, 4, 8, 3, 1, 7],
                          [2, 4, 5, 6, 1, 8, 3, 7, 0],
                          [2, 4, 5, 6, 8, 7, 3, 0, 1],
                          [0, 4, 5, 2, 8, 7, 6, 3, 1],
                          [4, 0, 5, 2, 8, 7, 6, 3, 1],
                          [4, 5, 1, 2, 0, 6, 3, 7, 8]]
        goal_state = [2, 4, 5, 6, 0, 8, 3, 1, 7]
        self.assertEqual([2, 2, 3, 6, 7, 10], ShortestPath(goal_state, initial_states))

    def test_large_movement(self):
        # Shortest solution has a length >= 15
        initial_states = [[5, 0, 2, 4, 3, 8, 7, 1, 6]]
        goal_state = [0, 3, 2, 4, 8, 1, 5, 7, 6]
        self.assertEqual([19], ShortestPath(goal_state, initial_states))

        initial_states = [[5, 0, 2, 4, 3, 8, 7, 1, 6],
                          [5, 3, 2, 0, 4, 8, 7, 1, 6],
                          [5, 3, 2, 0, 1, 8, 4, 7, 6],
                          [5, 3, 2, 0, 1, 8, 4, 7, 6],
                          [5, 0, 2, 4, 3, 8, 7, 1, 6]]
        goal_state = [0, 3, 2, 4, 8, 1, 5, 7, 6]
        self.assertEqual([19, 19, 19, 19, 19], ShortestPath(goal_state, initial_states))

        initial_states = [[7, 4, 3, 2, 5, 6, 0, 1, 8],
                          [4, 5, 3, 0, 1, 6, 7, 2, 8],
                          [5, 1, 3, 4, 2, 6, 0, 7, 8],
                          [5, 1, 3, 0, 4, 2, 7, 8, 6]]
        goal_state = [3, 4, 2, 0, 6, 7, 1, 8, 5]
        self.assertEqual([25, 24, 27, 22], ShortestPath(goal_state, initial_states))

    def test_examples(self):
        # Example test cases provided on Canvas assignment page
        initial_states = [[1, 2, 3, 4, 5, 6, 8, 7, 0]]
        goal_state = [1, 2, 3, 4, 5, 6, 8, 7, 0]
        self.assertEqual([0], ShortestPath(goal_state, initial_states))

        initial_states = [[1, 2, 3, 8, 0, 4, 7, 6, 5]]
        goal_state = [1, 3, 4, 8, 6, 2, 7, 0, 5]
        self.assertEqual([5], ShortestPath(goal_state, initial_states))

        initial_states = [[1, 2, 3, 8, 0, 4, 7, 6, 5]]
        goal_state = [2, 8, 1, 0, 4, 3, 7, 6, 5]
        self.assertEqual([9], ShortestPath(goal_state, initial_states))

        initial_states = [[1, 2, 3, 8, 0, 4, 7, 6, 5]]
        goal_state = [2, 8, 1, 4, 6, 3, 0, 7, 5]
        self.assertEqual([12], ShortestPath(goal_state, initial_states))

        initial_states = [[1, 3, 4, 8, 0, 5, 7, 2, 6],
                          [2, 3, 1, 7, 0, 8, 6, 5, 4],
                          [2, 3, 1, 8, 0, 4, 7, 6, 5]]
        goal_state = [1, 2, 3, 8, 0, 4, 7, 6, 5]
        self.assertEqual([6, 14, 16], ShortestPath(goal_state, initial_states))

        initial_states = [[1, 2, 3, 8, 0, 4, 7, 6, 5]]
        goal_state = [2, 3, 1, 8, 0, 4, 7, 6, 5]
        self.assertEqual([16], ShortestPath(goal_state, initial_states))

        initial_states = [[2, 8, 3, 1, 0, 4, 7, 6, 5],
                          [8, 7, 6, 1, 0, 5, 2, 3, 4]]
        goal_state = [1, 2, 3, 8, 0, 4, 7, 6, 5]
        self.assertEqual([4, 28], ShortestPath(goal_state, initial_states))

        initial_states = [[8, 6, 7, 2, 5, 4, 3, 0, 1],
                          [6, 4, 7, 8, 5, 0, 3, 2, 1]]
        goal_state = [1, 2, 3, 4, 5, 6, 7, 8, 0]
        self.assertEqual([31, 31], ShortestPath(goal_state, initial_states))

        initial_states = [[1, 2, 3, 8, 0, 4, 7, 6, 5]]
        goal_state = [5, 6, 7, 4, 0, 8, 3, 2, 1]
        self.assertEqual([30], ShortestPath(goal_state, initial_states))

        initial_states = [[8, 0, 6, 5, 4, 7, 2, 3, 1],
                          [6, 4, 1, 3, 0, 2, 7, 5, 8],
                          [1, 5, 8, 3, 2, 7, 0, 6, 4],
                          [3, 2, 8, 4, 5, 1, 6, 7, 0],
                          [0, 3, 5, 4, 2, 8, 6, 1, 7],
                          [7, 2, 5, 3, 1, 0, 6, 4, 8]]
        goal_state = [0, 1, 2, 3, 4, 5, 6, 7, 8]
        self.assertEqual([31, 14, 12, 12, 10, 15], ShortestPath(goal_state, initial_states))

        initial_states = [[4, 1, 2, 0, 8, 7, 6, 3, 5],
                          [1, 6, 2, 5, 7, 3, 0, 4, 8]]
        goal_state = [1, 2, 3, 4, 5, 6, 7, 8, 0]
        self.assertEqual([17, 10], ShortestPath(goal_state, initial_states))

if __name__ == '__main__':
    unittest.main()
