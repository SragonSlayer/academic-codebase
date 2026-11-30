import heapq
import unittest
from collections import deque

def Max_Flow_Fat(g):
    source, sink, edges = g

    graph = {}

    for u, v, capacity in edges:
        if u not in graph:
            graph[u] = {}
        if v not in graph:
            graph[v] = {}

        graph[u][v] = graph[u].get(v, 0) + capacity
        graph[v].setdefault(u, 0)

    original_edges = {}
    for u, v, capacity in edges:
        original_edges[(u, v)] = original_edges.get((u, v), 0) + capacity

    max_flow = 0

    while True:
        capacity = {node: 0 for node in graph}
        parent = {}

        capacity[source] = float('inf')
        pq = [(-capacity[source], source)]

        while pq:
            current_capacity, u = heapq.heappop(pq)
            current_capacity = -current_capacity

            if current_capacity < capacity[u]:
                continue

            if u == sink:
                break

            for v, residual in graph[u].items():
                new_capacity = min(current_capacity, residual)

                if new_capacity > capacity[v]:
                    capacity[v] = new_capacity
                    parent[v] = u
                    heapq.heappush(pq, (-new_capacity, v))

        if capacity[sink] == 0:
            break

        flow = capacity[sink]
        max_flow += flow

        v = sink

        while v != source:
            u = parent[v]
            graph[u][v] -= flow
            graph[v][u] += flow
            v = u

    result = []

    for (u, v), original_capacity in original_edges.items():
        flow = original_capacity - graph[u][v]

        if flow > 0:
            result.append((u, v, flow))

    result.sort()

    return max_flow, result

def Max_Flow_Short(g):
    source, sink, edges = g

    graph = {}

    for u, v, capacity in edges:
        if u not in graph:
            graph[u] = {}
        if v not in graph:
            graph[v] = {}

        graph[u][v] = graph[u].get(v, 0) + capacity
        graph[v].setdefault(u, 0)

    original_edges = {}
    for u, v, capacity in edges:
        original_edges[(u, v)] = original_edges.get((u, v), 0) + capacity

    max_flow = 0

    while True:
        parent = {source: None}
        queue = deque([source])

        while queue:
            u = queue.popleft()

            for v, residual in graph[u].items():
                if residual > 0 and v not in parent:
                    parent[v] = u
                    queue.append(v)

                    if v == sink:
                        break

            if sink in parent:
                break

        if sink not in parent:
            break

        flow = float('inf')
        v = sink

        while v != source:
            u = parent[v]
            flow = min(flow, graph[u][v])
            v = u

        max_flow += flow

        v = sink

        while v != source:
            u = parent[v]
            graph[u][v] -= flow
            graph[v][u] += flow
            v = u

    result = []

    for (u, v), original_capacity in original_edges.items():
        flow = original_capacity - graph[u][v]

        if flow > 0:
            result.append((u, v, flow))

    result.sort()

    return max_flow, result


# import time

# def benchmark(g, runs=10):
#     fat_times = []
#     short_times = []

#     for _ in range(runs):
#         start = time.perf_counter()
#         fat_result = Max_Flow_Fat(g)
#         fat_times.append(time.perf_counter() - start)

#         start = time.perf_counter()
#         short_result = Max_Flow_Short(g)
#         short_times.append(time.perf_counter() - start)

#     assert fat_result[0] == short_result[0]

#     return sum(fat_times) / runs, sum(short_times) / runs

# def generate_seq(k, length, seed):
#     import random
#     random.seed(seed)

#     possible_edges = [
#         (u, v) for u in range(k)
#         for v in range(u + 1, k)
#     ]

#     selected = random.sample(possible_edges, length)

#     graph = []

#     for u, v in selected:
#         graph.append((u, v, random.randint(5, 10)))

#     return graph

# class TestMST(unittest.TestCase):
#     def test_performance_edges(self):
#         vertices = 500

#         print("\nIncreasing Edge Count")
#         print("Edges | Fat Pipes | Short Pipes")

#         for edges in range(1000, 10001, 1000):
#             graph_edges = generate_seq(vertices, edges, 42)
#             g = (0, vertices - 1, graph_edges)

#             fat_time, short_time = benchmark(g)

#             print(
#                 f"{len(graph_edges):5} | "
#                 f"{fat_time:.6f} | "
#                 f"{short_time:.6f}"
#             )
#     def test_performance_density(self):
#         edges = 10000

#         print("\nIncreasing Graph Density")
#         print("Vertices | Edges | Density | Fat Pipes | Short Pipes")

#         for vertices in [500, 450, 400, 350, 300,
#                         250, 200, 180, 160, 142]:

#             graph_edges = generate_seq(vertices, edges, 42)
#             g = (0, vertices - 1, graph_edges)

#             fat_time, short_time = benchmark(g)

#             max_edges = vertices * (vertices - 1) // 2
#             density = len(graph_edges) / max_edges * 100

#             print(
#                 f"{vertices:8} | "
#                 f"{len(graph_edges):5} | "
#                 f"{density:6.2f}% | "
#                 f"{fat_time:.6f} | "
#                 f"{short_time:.6f}"
#             )


if __name__ == "__main__":
    unittest.main()