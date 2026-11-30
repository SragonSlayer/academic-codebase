import unittest
from collections import deque

def ShortestPath(goal, init):
    # Checking if the current state is valid
    def is_valid_state(state):
        return (
            isinstance(state, list)
            and len(state) == 9
            and all(type(value) is int for value in state)
            and sorted(state) == list(range(9))
        )
    # If the goal state is not valid, return a list of None values with the same length as the initial states
    if not is_valid_state(goal):
        return [None]*len(init)

    # Convert the goal state to a tuple for consistent hashing in the distance dictionary
    goal = tuple(goal)
    # Initialize the BFS
    distance = {goal: 0}
    queue = deque([goal])

    # Perform BFS to find the shortest path from each initial state to the goal state
    while queue:
        state = queue.popleft()
        zero_index = state.index(0)
        row, col = divmod(zero_index, 3)

        neighbors = []
        # Determine the possible moves for the blank space (0) based on its current position
        if row > 0:
            neighbors.append(zero_index - 3)
        if row < 2:
            neighbors.append(zero_index + 3)
        if col > 0:
            neighbors.append(zero_index - 1)
        if col < 2:
            neighbors.append(zero_index + 1)
        for neighbor_index in neighbors:
            next_state = list(state)
            next_state[zero_index], next_state[neighbor_index] = (next_state[neighbor_index], next_state[zero_index])

            next_state = tuple(next_state)
            # Check if the next state has been visited before adding it to the queue
            if next_state not in distance:
                distance[next_state] = distance[state] + 1
                queue.append(next_state)
    results = []
    # Collect the results for each initial state based on the computed distances
    for state in init:
        if not is_valid_state(state):
            results.append(None)
        else:
            results.append(distance.get(tuple(state)))
    return results


# class TestShortestPath(unittest.TestCase):
#     def test_supplied_cases(self):
#         cases = [
#             (
#                 [1, 2, 3, 4, 5, 6, 8, 7, 0],
#                 [[1, 2, 3, 4, 5, 6, 8, 7, 0]],
#                 [0],
#             ),
#             (
#                 [1, 3, 4, 8, 6, 2, 7, 0, 5],
#                 [[1, 2, 3, 8, 0, 4, 7, 6, 5]],
#                 [5],
#             ),
#             (
#                 [2, 8, 1, 0, 4, 3, 7, 6, 5],
#                 [[1, 2, 3, 8, 0, 4, 7, 6, 5]],
#                 [9],
#             ),
#             (
#                 [2, 8, 1, 4, 6, 3, 0, 7, 5],
#                 [[1, 2, 3, 8, 0, 4, 7, 6, 5]],
#                 [12],
#             ),
#             (
#                 [1, 2, 3, 8, 0, 4, 7, 6, 5],
#                 [
#                     [1, 3, 4, 8, 0, 5, 7, 2, 6],
#                     [2, 3, 1, 7, 0, 8, 6, 5, 4],
#                     [2, 3, 1, 8, 0, 4, 7, 6, 5],
#                 ],
#                 [6, 14, 16],
#             ),
#             (
#                 [2, 3, 1, 8, 0, 4, 7, 6, 5],
#                 [[1, 2, 3, 8, 0, 4, 7, 6, 5]],
#                 [16],
#             ),
#             (
#                 [1, 2, 3, 8, 0, 4, 7, 6, 5],
#                 [
#                     [2, 8, 3, 1, 0, 4, 7, 6, 5],
#                     [8, 7, 6, 1, 0, 5, 2, 3, 4],
#                 ],
#                 [4, 28],
#             ),
#             (
#                 [1, 2, 3, 4, 5, 6, 7, 8, 0],
#                 [
#                     [8, 6, 7, 2, 5, 4, 3, 0, 1],
#                     [6, 4, 7, 8, 5, 0, 3, 2, 1],
#                 ],
#                 [31, 31],
#             ),
#             (
#                 [5, 6, 7, 4, 0, 8, 3, 2, 1],
#                 [[1, 2, 3, 8, 0, 4, 7, 6, 5]],
#                 [30],
#             ),
#             (
#                 [0, 1, 2, 3, 4, 5, 6, 7, 8],
#                 [
#                     [8, 0, 6, 5, 4, 7, 2, 3, 1],
#                     [6, 4, 1, 3, 0, 2, 7, 5, 8],
#                     [1, 5, 8, 3, 2, 7, 0, 6, 4],
#                     [3, 2, 8, 4, 5, 1, 6, 7, 0],
#                     [0, 3, 5, 4, 2, 8, 6, 1, 7],
#                     [7, 2, 5, 3, 1, 0, 6, 4, 8],
#                 ],
#                 [31, 14, 12, 12, 10, 15],
#             ),
#             (
#                 [1, 2, 3, 4, 5, 6, 7, 8, 0],
#                 [
#                     [4, 1, 2, 0, 8, 7, 6, 3, 5],
#                     [1, 6, 2, 5, 7, 3, 0, 4, 8],
#                 ],
#                 [17, 10],
#             ),
#         ]

#         for goal, initial_states, expected in cases:
#             with self.subTest(goal=goal, initial_states=initial_states):
#                 self.assertEqual(expected, ShortestPath(goal, initial_states))


# if __name__ == "__main__":
#     unittest.main()
