from collections import deque


def distance(graph: dict[str, list[str]], source: str) -> dict[str, int]:
    found = {source: 0}
    pending = deque([source])
    while pending:
        node = pending.popleft()
        for next_node in graph.get(node, []):
            if next_node not in found:
                found[next_node] = found[node] + 1
                pending.append(next_node)
    return found


if __name__ == "__main__":
    graph = {"A": ["B", "C"], "B": ["D"], "C": ["D"]}
    print(sorted(distance(graph, "A").items()))
