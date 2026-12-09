from heapq import heappop, heappush
from itertools import islice
from os import listdir


# Any shortest simple path has at most 24,999 edges of weight at most 10**12.
INF = 10**18


def solve(tokens):
    node_count, edge_count, query_count = next(tokens), next(tokens), next(tokens)
    graph = [[] for _ in range(node_count)]
    for source, target, weight in islice(zip(tokens, tokens, tokens), edge_count):
        graph[source].append((target, weight))

    queries = {}
    answers = ["-1"] * query_count
    for index, (source, target) in enumerate(zip(tokens, tokens)):
        if source == target:
            answers[index] = "0"
        elif graph[source]:
            queries.setdefault(source, {}).setdefault(target, []).append(index)

    distances = [INF] * node_count
    target_flags = bytearray(node_count)
    for source, targets in queries.items():
        distances[source] = 0
        touched = [source]
        queue = [(0, source)]
        remaining = len(targets)
        for target in targets:
            target_flags[target] = 1
        while queue:
            distance, node = heappop(queue)
            if distance != distances[node]:
                continue
            if target_flags[node]:
                # A nonstale pop finalizes this target, even with zero-weight edges.
                remaining -= 1
                if remaining == 0:
                    break
            for neighbor, weight in graph[node]:
                candidate = distance + weight
                previous = distances[neighbor]
                if candidate < previous:
                    distances[neighbor] = candidate
                    if previous == INF:
                        touched.append(neighbor)
                    heappush(queue, (candidate, neighbor))

        for target, indices in targets.items():
            target_flags[target] = 0
            if distances[target] != INF:
                answer = str(distances[target])
                for index in indices:
                    answers[index] = answer
        for node in touched:
            distances[node] = INF
    return answers


def main():
    name, = listdir("/input")
    with open("/input/" + name, "rb") as case:
        answers = solve(map(int, case.read().split()))
    with open("/output/" + name.removesuffix(".in") + ".out", "w", encoding="ascii") as output:
        output.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
