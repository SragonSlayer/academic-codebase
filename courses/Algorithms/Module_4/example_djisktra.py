import unittest

def dijkstra(graph, start):
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    visited = set()

    while len(visited) < len(graph):
        unvisited = (node for node in graph if node not in visited)
        current_node = min(unvisited, key=distances.get)
        current_distance = distances[current_node]
        if current_distance == float('inf'):
            break
        visited.add(current_node)

        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight
            if neighbor not in visited and distance < distances[neighbor]:
                distances[neighbor] = distance

    return distances

class TestDijkstra(unittest.TestCase):
    def test_dijkstra(self):
        # Example test case for Dijkstra's algorithm
        graph = {
            'A': {'B': 6, 'D': 1},
            'B': {'A': 6, 'C': 5, 'D': 2, 'E': 3},
            'C': {'B': 5, 'E': 5},
            'D': {'A': 1, 'B': 2, 'E': 1},
            'E': {'B': 3, 'C': 5, 'D': 1},
        }
        start = 'A'
        expected = {'A': 0, 'B': 3, 'C': 7, 'D': 1, 'E': 2}
        result = dijkstra(graph, start)
        self.assertEqual(result, expected)

    def test_negative(self):
        # # Example test case for Dijkstra's algorithm with negative weights
        # graph = {
        #     'A': {'B': 5, 'C': 6},
        #     'B': {'A': 5, 'C': -3},
        #     'C': {'A': 6, 'B': -3},
        # }
        # start = 'A'
        # expected = {'A': 0, 'B': 3, 'C': 2}
        # result = dijkstra(graph, start)
        # self.assertEqual(result, expected)\