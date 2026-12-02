# 04 · Functions, defaults, and scope


Specify inputs and results and avoid accidentally shared mutable state.

## How it works

Functions bind arguments to local names. Rebinding a parameter does not change the caller's existing binding, but mutation can be observed through aliases. Keyword-only arguments can clarify options. A closure keeps access to names in its enclosing scope, and `nonlocal` can rebind an enclosing function's name.

Default values are evaluated when a function is defined. If a function should make a new container for each call, use `None` as a sentinel and create the container inside the function.

## Run the example

[Source file](../examples/04.py)

```sh
python examples/04.py
```


```python
def append_value(value: int, output: list[int] | None = None) -> list[int]:
    if output is None:
        output = []
    output.append(value)
    return output


if __name__ == "__main__":
    print(append_value(1), append_value(2))
```


### Expected output

```text
[1] [2]
```


## Trace the result

Each call with no explicit list allocates its own list and returns one element. The second call does not see the first list.

## A mistake to debug

Using `output=[]` in the signature and appending into it can retain results from earlier calls. Test two independent calls in the same process.

## Try it

Add a keyword-only option that returns a copy when the caller supplies an output list.

[Practice problem P04](../practice/questions.md#p04)
