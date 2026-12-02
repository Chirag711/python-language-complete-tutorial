# 07 · Dictionaries, sets, and maintaining counts


Choose hash-backed collections and use stable ordering intentionally.

## How it works

Dictionaries map hashable keys to values and preserve insertion order. Sets contain distinct hashable values and should not be used to promise a display order. Hash-based lookups are ordinarily constant time on average. Equality and hashing of stored keys must remain consistent.

A frequency table preserves the invariant that each stored count matches the processed prefix. Use `dict.get` to supply an initial count, or `collections.Counter` for frequency operations. Sort explicitly when reporting order should be independent of arrival order.

## Run the example

[Source file](../examples/07.py)

```sh
python examples/07.py
```


```python
def frequencies(words: list[str]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts


if __name__ == "__main__":
    print(sorted(frequencies(["pear", "apple", "apple"]).items()))
```


### Expected output

```text
[('apple', 2), ('pear', 1)]
```


## Trace the result

`pear` is inserted before `apple`, but sorting the pairs puts `apple` first. Each occurrence adds one to its key's count.

## A mistake to debug

A list is unhashable because it is mutable. A tuple is hashable only when all of its elements are hashable as well.

## Try it

Show how to group words by their first letter without accidentally sharing one list between groups.

[Practice problem P07](../practice/questions.md#p07)
