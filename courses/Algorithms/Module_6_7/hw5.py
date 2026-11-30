import unittest
import heapq

def MST_Kruskal(edges):
    # Get all unique vertices
    vertices = set()
    for u, v, weight in edges:
        vertices.add(u)
        vertices.add(v)

    # Assign each vertex to its own group
    parent = {v: v for v in vertices}
    rank = {v: 0 for v in vertices}

    # Find the group a vertex belongs to
    def find(v):
        if parent[v] != v:
            parent[v] = find(parent[v])
        return parent[v]

    # Combine two groups
    def union(u, v):
        group_u = find(u)
        group_v = find(v)

        if group_u == group_v:
            return False

        if rank[group_u] < rank[group_v]:
            parent[group_u] = group_v
        elif rank[group_u] > rank[group_v]:
            parent[group_v] = group_u
        else:
            parent[group_v] = group_u
            rank[group_u] += 1

        return True

    # Sort edges by weight
    edges = sorted(edges, key=lambda edge: edge[2])

    mst = []
    total_weight = 0

    # Test each edge in order of increasing weight
    for u, v, weight in edges:

        if union(u, v):

            # Add edge to MST
            mst.append((min(u, v), max(u, v)))
            total_weight += weight

        # Stop when all vertices are connected
        if len(mst) == len(vertices) - 1:
            break

    # Check if the graph is not connected
    if len(mst) != len(vertices) - 1:
        raise ValueError("Graph is disconnected")

    return (total_weight, mst)


def MST_Prim(edges):
    total_vertecies = set()
    adjacency_list = {}

    # Get all vertices and create an empty list for each
    for u, v, weight in edges:
        total_vertecies.add(u)
        total_vertecies.add(v)

        if u not in adjacency_list:
            adjacency_list[u] = []
        if v not in adjacency_list:
            adjacency_list[v] = []

        # Add each vertex's connections to its list
        adjacency_list[u].append((weight, u, v))
        adjacency_list[v].append((weight, v, u))

    # Start with a random vertex
    starting_vertex = next(iter(total_vertecies))

    # Initialize visited vertices, mst edges, and total weight
    visited_vertices = {starting_vertex}
    mst_edges = []
    total_weight = 0

    # Create a min heap with the starting vertex's connections
    min_heap = adjacency_list[starting_vertex][:]
    heapq.heapify(min_heap)

    # Continue until all vertices have been visited
    while len(visited_vertices) < len(total_vertecies):

        # If the heap is empty, the graph is disconnected
        if not min_heap:
            raise ValueError("Graph is disconnected")

        # Get the smallest edge
        weight, u, v = heapq.heappop(min_heap)

        # Skip edges that connect two visited vertices
        if v in visited_vertices:
            continue

        # Add the edge and vertex to the MST
        visited_vertices.add(v)
        mst_edges.append((min(u, v), max(u, v)))
        total_weight += weight

        # Add the new vertex's unvisited connections to the heap
        for weight, current, neighbor in adjacency_list[v]:
            if neighbor not in visited_vertices:
                heapq.heappush(min_heap, (weight, current, neighbor))

    return (total_weight, mst_edges)

# class TestMST(unittest.TestCase):
#     def check_mst(self, g, result, correct_w, correct_mst=None):
#             """
#             Check that result = (weight, edges) is a minimum spanning tree of g.
#             If correct_mst is given (graphs with a unique MST), the edge set must
#             also match it exactly.
#             """
#             weight, edges = result
#             self.assertEqual(weight, correct_w)
    
#             # Lightest weight for each vertex pair (handles duplicate edges)
#             best = {}
#             for u, v, w in g:
#                 key = (min(u, v), max(u, v))
#                 best[key] = min(w, best.get(key, w))
#             vertices = {x for u, v, _ in g for x in (u, v)}
    
#             self.assertEqual(len(edges), len(vertices) - 1, "MST must have V-1 edges")
#             for u, v in edges:
#                 self.assertLess(u, v, f"edge ({u!r}, {v!r}) must have u < v")
#                 self.assertIn((u, v), best, f"edge ({u!r}, {v!r}) is not in the graph")
    
#             # V-1 edges that connect every vertex form a spanning tree
#             parent = {x: x for x in vertices}
#             def find(x):
#                 while parent[x] != x:
#                     parent[x] = parent[parent[x]]
#                     x = parent[x]
#                 return x
#             for u, v in edges:
#                 parent[find(u)] = find(v)
#             self.assertEqual(len({find(x) for x in vertices}), 1, "MST must connect every vertex")
    
#             # The returned weight must match the edges returned
#             self.assertEqual(sum(best[e] for e in edges), correct_w)
    
#             if correct_mst is not None:
#                 self.assertEqual(set(edges), set(correct_mst))
#     def check_both(self, g, correct_w, correct_mst=None):
#             self.check_mst(g, MST_Kruskal(list(g)), correct_w, correct_mst)
#             self.check_mst(g, MST_Prim(list(g)), correct_w, correct_mst)

#     def test_fixed_vertecies_varying_density(self):
#         import time
#         # Test with a fixed number of vertices and varying edge densities with 6 sizes and plotting running time of each
#         # All tests have 2000 vertecies and varying edge densities
#         # Run 10 tests for each density and take the average running time for each algorithm
#         import random
#         for density in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]:
#             kruskal_times = []
#             prim_times = []
#             for _ in range(10):
#                 edges = []
#                 num_vertices = 2000
#                 num_edges = int(num_vertices * (num_vertices - 1) / 2 * density)
#                 for _ in range(num_edges):
#                     u = random.randint(0, num_vertices - 1)
#                     v = random.randint(0, num_vertices - 1)
#                     while u == v:
#                         v = random.randint(0, num_vertices - 1)
#                     weight = random.randint(1, 100)
#                     edges.append((u, v, weight))
#                 start_time = time.time()
#                 MST_Kruskal(edges)
#                 kruskal_times.append(time.time() - start_time)

#                 start_time = time.time()
#                 MST_Prim(edges)
#                 prim_times.append(time.time() - start_time)

#             avg_kruskal_time = sum(kruskal_times) / len(kruskal_times)
#             avg_prim_time = sum(prim_times) / len(prim_times)

#             print(f"Density: {density}, Avg Kruskal Time: {avg_kruskal_time:.6f}s, Avg Prim Time: {avg_prim_time:.6f}s")

    # def test_fixed_edges_varying_vertecies(self):
    #     import time
    #     import random

    #     # Test with a fixed edge-to-vertex ratio and varying number of vertices
    #     # All tests have approximately 5 edges per vertex
    #     # Run 10 tests for each size and take the average running time

    #     for num_vertices in [20000, 40000, 60000, 80000, 100000,
    #                         120000, 140000, 160000, 180000, 200000]:

    #         kruskal_times = []
    #         prim_times = []

    #         num_edges = num_vertices * 5

    #         for _ in range(10):
    #             edges = []

    #             for _ in range(num_edges):
    #                 u = random.randint(0, num_vertices - 1)
    #                 v = random.randint(0, num_vertices - 1)

    #                 while u == v:
    #                     v = random.randint(0, num_vertices - 1)

    #                 weight = random.randint(1, 100)
    #                 edges.append((u, v, weight))

    #             start_time = time.time()
    #             MST_Kruskal(edges)
    #             kruskal_times.append(time.time() - start_time)

    #             start_time = time.time()
    #             MST_Prim(edges)
    #             prim_times.append(time.time() - start_time)

    #         avg_kruskal_time = sum(kruskal_times) / len(kruskal_times)
    #         avg_prim_time = sum(prim_times) / len(prim_times)

    #         print(f"Num Vertices: {num_vertices}, Avg Kruskal Time: {avg_kruskal_time:.6f}s, Avg Prim Time: {avg_prim_time:.6f}s")

# if __name__ == "__main__":
#     unittest.main()
