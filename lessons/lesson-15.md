# 15 · Algorithms, queues, and graph traversal


Use binary-search boundaries and breadth-first traversal with realistic costs.

## How it works

In a sorted sequence, `bisect_left` and `bisect_right` locate the interval occupied by a key in logarithmic comparisons. Inserting in the middle of a Python list still takes linear time because later references shift.

Breadth-first search uses a queue, not recursive calls. `collections.deque.popleft()` removes the front without shifting all elements. Mark each node when it is enqueued. For adjacency lists and expected constant-time visited lookup, BFS costs O(V+E).

## Run the example

[Source file](../examples/15.py)

```sh
python examples/15.py
```


```python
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
```


### Expected output

```text
[('A', 0), ('B', 1), ('C', 1), ('D', 2)]
```


## Trace the result

Node A discovers B and C at depth one. B finds D at depth two and C skips the already discovered D.

## A mistake to debug

Changing `popleft` to `pop` changes the traversal to depth first. Track parents at first discovery to reconstruct one shortest path.

## Try it

Add an unreachable vertex and report its distance with an explicit sentinel.

[Practice problem P15](../practice/questions.md#p15)
