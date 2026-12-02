# 05 · Sequences, slicing, and aliases


Use common list and tuple operations with clear copying semantics.

## How it works

A list is a mutable ordered sequence. A tuple is an immutable sequence whose members can still refer to mutable objects. Slices use half-open indexes and can include a step. Creating a list slice copies references to the selected elements.

Assignment without copying can make two names refer to the same object. A shallow copy gives a new outer container and retains references to nested values. Use separate objects for each row of a mutable matrix.

## Run the example

[Source file](../examples/05.py)

```sh
python examples/05.py
```


```python
if __name__ == "__main__":
    original = [[1]]
    copy = original[:]
    copy[0].append(2)
    print(original is copy, original)
```


### Expected output

```text
False [[1, 2]]
```


## Trace the result

The first outer list is distinct from its slice. Both lists still refer to the same nested row, so appending changes the row visible through both.

## A mistake to debug

`[[0] * columns] * rows` repeats a reference to one row. Use a list comprehension to create distinct rows.

## Try it

Show a mutation that affects only the outer copy and a mutation that affects both nested rows.

[Practice problem P05](../practice/questions.md#p05)
