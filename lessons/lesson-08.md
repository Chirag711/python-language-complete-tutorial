# 08 · Comprehensions, key functions, and sorting


Build derived values clearly and exploit stable sorting.

## How it works

A comprehension creates a new collection. Filters apply in order as written, and nested loops resemble equivalent `for` loops. Prefer an explicit loop when transformation and error handling would make a comprehension dense.

`sorted` returns a new list. `list.sort` modifies an existing list and returns `None`. Both are stable. A `key` function is evaluated for each input element, and a tuple key expresses a lexicographic sort with deterministic tie-break rules.

## Run the example

[Source file](../examples/08.py)

```sh
python examples/08.py
```


```python
if __name__ == "__main__":
    jobs = [(2, "Pear"), (1, "Apple"), (2, "Plum")]
    ordered = sorted(jobs, key=lambda job: job[0])
    print(*(name for _, name in ordered))
```


### Expected output

```text
Apple Pear Plum
```


## Trace the result

Sorting by priority moves Apple first and keeps the two priority-2 records in their original relative order.

## A mistake to debug

Assigning `records = records.sort()` replaces the binding with `None`. Choose `sorted(records)` when you need a new result.

## Try it

Sort by descending priority while using ascending names to break ties.

[Practice problem P08](../practice/questions.md#p08)
