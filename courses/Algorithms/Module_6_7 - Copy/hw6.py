import random
import string
import time

def editDistance(a: str, b: str) -> int:
    if len(b) > len(a):
        a, b = b, a

    distances = list(range(len(b) + 1))

    for row, char_a in enumerate(a, start=1):
        diagonal = distances[0]
        distances[0] = row

        for column, char_b in enumerate(b, start=1):
            above = distances[column]
            substitution_cost = 0 if char_a == char_b else 1
            distances[column] = min(
                above + 1,
                distances[column - 1] + 1,
                diagonal + substitution_cost,
            )
            diagonal = above

    return distances[-1]


def benchmark_edit_distance() -> None:
    alphabet = string.ascii_lowercase
    repetitions = 10

    print("String length | Average time (seconds)")
    for length in range(100, 1001, 100):
        elapsed_times = []

        for _ in range(repetitions):
            a = "".join(random.choices(alphabet, k=length))
            b = "".join(random.choices(alphabet, k=length))

            start_time = time.perf_counter()
            editDistance(a, b)
            elapsed_times.append(time.perf_counter() - start_time)

        average_time = sum(elapsed_times) / repetitions
        print(f"{length:13d} | {average_time:.6f}")


if __name__ == "__main__":
    benchmark_edit_distance()