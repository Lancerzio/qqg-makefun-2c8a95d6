from heapq import heappop, heappush
from itertools import islice
from os import listdir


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

    # A stored distance belongs to the search whose generation wrote it.
    distances = [0] * node_count
    generations = [0] * node_count
    target_flags = bytearray(node_count)
    for generation, (source, targets) in enumerate(queries.items(), start=1):
        distances[source] = 0
        generations[source] = generation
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
                if generations[neighbor] != generation or candidate < distances[neighbor]:
                    distances[neighbor] = candidate
                    generations[neighbor] = generation
                    heappush(queue, (candidate, neighbor))

        for target, indices in targets.items():
            target_flags[target] = 0
            if generations[target] == generation:
                answer = str(distances[target])
                for index in indices:
                    answers[index] = answer
    return answers


def main():
    name, = listdir("/input")
    with open("/input/" + name, "rb") as case:
        answers = solve(map(int, case.read().split()))
    with open("/output/" + name.removesuffix(".in") + ".out", "w", encoding="ascii") as output:
        output.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
