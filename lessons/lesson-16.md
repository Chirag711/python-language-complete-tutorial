# 16 · Concurrency, asyncio, and task lifetime


Choose among asynchronous I/O, threads, and processes.

## How it works

`async def` creates a coroutine function. Calling it creates a coroutine object. An event loop runs coroutines, which can suspend at `await`. `asyncio.TaskGroup` waits for its tasks on exit and cancels remaining tasks when a non-cancellation failure occurs.

Threads are useful for many blocking I/O workloads. For CPU-bound Python on conventional CPython builds with a GIL, a process pool can run independent work in separate processes, at the cost of startup and serialization. Keep blocking I/O or computation out of a shared asynchronous event loop.

## Run the example

[Source file](../examples/16.py)

```sh
python examples/16.py
```


```python
import asyncio


async def square(value: int) -> int:
    await asyncio.sleep(0)
    return value * value


async def main() -> None:
    async with asyncio.TaskGroup() as group:
        first = group.create_task(square(2))
        second = group.create_task(square(3))
    print(first.result(), second.result())


if __name__ == "__main__":
    asyncio.run(main())
```


### Expected output

```text
4 9
```


## Trace the result

The tasks suspend separately and both finish before the task-group context exits. Reading their results afterward gives 4 and 9 in the chosen print order.

## A mistake to debug

Calling `time.sleep` inside a coroutine blocks that event loop thread. Use an async alternative or deliberately offload a blocking operation.

## Try it

Make one task raise inside a task group and observe how its sibling is cancelled.

[Practice problem P14](../practice/questions.md#p14)
