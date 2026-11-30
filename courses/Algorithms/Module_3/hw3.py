import unittest

def dHeapSort(arr, d=2):
    # If d < 2, raise a ValueError
    if d < 2:
        raise ValueError("d must be greater than or equal to 2")

    # Else, sort by calling maxHeapify and then extracting the maximum element 
    # repeatedly pulling the largest to the root of the heap
    n = len(arr)
    for i in range((n - 2) // d, -1, -1):
        maxHeapify(arr, i, n, d)

    # After building the max heap, repeatedly extract the maximum 
    # element and rebuild the heap with a slightly smaller heap
    for end in range(n - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        maxHeapify(arr, 0, end, d)

    return arr

def maxHeapify(arr, i, heap_size, d):
    # Assume the largest element is at index i
    current_largest = i

    # Check if the any node is larger than the current node, then update the largest index to that
    for child_offset in range(1, d + 1):
        child_index = d * i + child_offset

        if child_index < heap_size:
            if arr[child_index] > arr[current_largest]:
                current_largest = child_index
    # If the largest element is not the current node then swap and recursively call maxHeapify()
    if current_largest != i:
        arr[i], arr[current_largest] = arr[current_largest], arr[i]
        maxHeapify(arr, current_largest, heap_size, d)


def increaseCounter():
    global comparisons
    comparisons += 1
def countComparisons(arr, d=2):
    global comparisons
    comparisons = 0
    # If d < 2, raise a ValueError
    if d < 2:
        raise ValueError("d must be greater than or equal to 2")

    # Else, sort by calling maxHeapify and then extracting the maximum element 
    # repeatedly pulling the largest to the root of the heap
    n = len(arr)
    for i in range((n - 2) // d, -1, -1):
        maxHeapify(arr, i, n, d, comparisons)

    # After building the max heap, repeatedly extract the maximum 
    # element and rebuild the heap with a slightly smaller heap
    for end in range(n - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        maxHeapify(arr, 0, end, d, comparisons)

    return comparisons

def maxHeapify(arr, i, heap_size, d, comparisons=0):
    # Assume the largest element is at index i
    current_largest = i

    # Check if the any node is larger than the current node, then update the largest index to that
    for child_offset in range(1, d + 1):
        child_index = d * i + child_offset

        if child_index < heap_size:
            # Increase counter any time we compare two elements
            increaseCounter()
            if arr[child_index] > arr[current_largest]:
                current_largest = child_index

    # If the largest element is not the current node then swap and recursively call maxHeapify()
    if current_largest != i:
        arr[i], arr[current_largest] = arr[current_largest], arr[i]
        maxHeapify(arr, current_largest, heap_size, d, comparisons)






class Testing(unittest.TestCase):
    def test_dHeapSort(self):
        self.assertEqual(dHeapSort([5, 2, 9, 1, 7], 3), [1, 2, 5, 7, 9])
        self.assertEqual(dHeapSort([4, 1, 3, 1, 2]), [1, 1, 2, 3, 4])
        self.assertEqual(dHeapSort([], 2), [])
        self.assertEqual(dHeapSort([42], 4), [42])
        with self.assertRaises(ValueError):
            dHeapSort([3, 1, 2], 1)

    def test_countComparisons(self):
        self.assertEqual(countComparisons([1, 2, 3], 2), 3)



if __name__ == "__main__":
    unittest.main()