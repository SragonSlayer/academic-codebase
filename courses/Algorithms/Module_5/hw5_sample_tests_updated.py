# Course: CS 514 - Algorithms
# Assignment: Homework #5
# Description: Test cases for Kruskal's and Prim's algorithms.
#

import unittest
from hw5 import MST_Kruskal, MST_Prim
import random
import igraph


def generate_connected_graph(num_v=None, num_edges=None):
    """
    Generate a random connected, undirected graph with weighted edges and a
    unique MST. Spanning-tree edges have weight 1 and all other edges have
    weight 2-10, so the MST is exactly the random spanning tree.

    Extra edges are chosen by picking random vertex pairs and skipping pairs
    already used, so memory is O(E). This is fast for sparse graphs; it slows
    down only when num_edges is close to num_v * (num_v - 1) / 2.
    """
    if num_v is None:
        num_v = random.randint(10, 100)
    if num_edges is None:
        num_edges = random.randint(num_v - 1, num_v * (num_v - 1) // 2)
    vertex_list = list(range(num_v))
    edge_list = []
    used = set()

    # Random spanning tree with weight-1 edges: the unique MST
    for v in range(1, num_v):
        u = random.randint(0, v - 1)
        edge_list.append((u, v, 1))
        used.add((u, v))

    # Extra edges with weights larger than 1
    while len(edge_list) < num_edges:
        u, v = random.randrange(num_v), random.randrange(num_v)
        if u == v:
            continue
        if u > v:
            u, v = v, u
        if (u, v) not in used:
            used.add((u, v))
            edge_list.append((u, v, random.randint(2, 10)))

    return (edge_list, vertex_list)


def MST_igraph(edge_list, vertex_list):
    g = igraph.Graph()
    g.add_vertices(vertex_list)
    for u, v, weight in edge_list:
        g.add_edge(u, v, weight=weight)

    mst = g.spanning_tree(weights='weight')

    # Normalize to (u, v) with u < v
    mst_edge_list = [(min(e.source, e.target), max(e.source, e.target)) for e in mst.es]
    mst_weight = sum(e["weight"] for e in mst.es)
    return (mst_weight, mst_edge_list)


class Testing(unittest.TestCase):

    def check_mst(self, g, result, correct_w, correct_mst=None):
        """
        Check that result = (weight, edges) is a minimum spanning tree of g.
        If correct_mst is given (graphs with a unique MST), the edge set must
        also match it exactly.
        """
        weight, edges = result
        self.assertEqual(weight, correct_w)

        # Lightest weight for each vertex pair (handles duplicate edges)
        best = {}
        for u, v, w in g:
            key = (min(u, v), max(u, v))
            best[key] = min(w, best.get(key, w))
        vertices = {x for u, v, _ in g for x in (u, v)}

        self.assertEqual(len(edges), len(vertices) - 1, "MST must have V-1 edges")
        for u, v in edges:
            self.assertLess(u, v, f"edge ({u!r}, {v!r}) must have u < v")
            self.assertIn((u, v), best, f"edge ({u!r}, {v!r}) is not in the graph")

        # V-1 edges that connect every vertex form a spanning tree
        parent = {x: x for x in vertices}
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        for u, v in edges:
            parent[find(u)] = find(v)
        self.assertEqual(len({find(x) for x in vertices}), 1, "MST must connect every vertex")

        # The returned weight must match the edges returned
        self.assertEqual(sum(best[e] for e in edges), correct_w)

        if correct_mst is not None:
            self.assertEqual(set(edges), set(correct_mst))

    def check_both(self, g, correct_w, correct_mst=None):
        self.check_mst(g, MST_Kruskal(list(g)), correct_w, correct_mst)
        self.check_mst(g, MST_Prim(list(g)), correct_w, correct_mst)

    def test_simple_graph(self):
        # Graphs with only two nodes
        self.check_both([(0, 1, 4)], 4, [(0, 1)])
        self.check_both([("A", "B", -1)], -1, [("A", "B")])

        # Graph with three nodes
        self.check_both([(0, 1, 2), (0, 2, 4), (1, 2, -1)], 1, [(0, 1), (1, 2)])

        # Graph that is a single path
        self.check_both([(0, 1, 2), (1, 2, 6), (2, 3, 10), (3, 4, 5), (4, 5, 10)],
                        33, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)])

    def test_complex_graph(self):
        # Duplicated edges. Not a unique MST: (1,3) and (3,4) both weigh 3.
        g = [(1, 2, 12), (1, 6, 5), (1, 2, 1), (1, 3, 3), (2, 5, 3), (2, 4, 1),
             (2, 3, 9), (3, 4, 3), (3, 6, 7), (4, 5, 1)]
        self.check_both(g, 11)

        # Polygon with diagonals. Not a unique MST: several weight-2 edges from A.
        g = [("A", "B", 2), ("B", "C", 1), ("C", "D", 4), ("A", "D", 2),
             ("A", "C", 2), ("B", "D", 1)]
        self.check_both(g, 4)

        g = [(0, 1, 2), (0, 4, 1), (0, 3, 1), (0, 2, 3), (1, 4, 3), (1, 3, 4),
             (1, 2, 1), (2, 3, 1), (2, 4, 2), (3, 4, 6)]
        self.check_both(g, 4, [(0, 4), (0, 3), (1, 2), (2, 3)])

        # Input edge (4, 3, 5) has u > v; the output must still use u < v.
        g = [(1, 2, 6), (1, 4, 5), (1, 3, 1), (2, 3, 5), (2, 5, 3), (4, 3, 5),
             (4, 6, 2), (3, 5, 6), (3, 6, 4), (5, 6, 6)]
        self.check_both(g, 15, [(1, 3), (4, 6), (2, 5), (3, 6), (2, 3)])

    def test_random_graphs(self):
        for _ in range(100):
            edge_list, vertex_list = generate_connected_graph()
            correct_w, correct_mst = MST_igraph(edge_list, vertex_list)
            self.check_both(edge_list, correct_w, correct_mst)

    def test_graph_examples(self):
        g = [(0, 1, 1), (0, 2, 5), (1, 2, 1), (2, 3, 2), (1, 3, 6)]
        self.check_both(g, 4, [(0, 1), (1, 2), (2, 3)])

        g = [(0, 1, 2), (0, 3, 6), (1, 2, 3), (1, 3, 8), (1, 4, 5), (2, 4, 7), (3, 4, 9)]
        self.check_both(g, 16, [(0, 1), (0, 3), (1, 2), (1, 4)])

        # CLRS example. Not a unique MST: (a,h) and (b,c) both weigh 8.
        # One valid MST: (a,b), (a,h), (g,h), (c,i), (f,g), (c,f), (c,d), (d,e)
        g = [("a", "b", 4), ("a", "h", 8), ("b", "h", 11), ("b", "c", 8), ("c", "i", 2),
             ("c", "d", 7), ("c", "f", 4), ("h", "i", 7), ("h", "g", 1), ("i", "g", 6),
             ("g", "f", 2), ("d", "e", 9), ("d", "f", 14), ("f", "e", 10)]
        self.check_both(g, 37)


if __name__ == "__main__":
    unittest.main()
