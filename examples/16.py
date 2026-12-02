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
