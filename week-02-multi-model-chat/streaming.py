
import asyncio


async def generate_chunks():
    chunks = ["Hello ", "Welcome ", "to AI Chat!"]

    for chunk in chunks:
        await asyncio.sleep(0.1)
        yield chunk


async def collect_stream(generator=None):
    if generator is None:
        generator = generate_chunks()

    result = ""

    async for chunk in generator:
        result += chunk

    return result


async def interrupted_stream():
    chunks = ["Hello ", "Welcome "]

    for chunk in chunks:
        yield chunk

    raise RuntimeError("Stream interrupted")


async def main():
    try:
        result = await collect_stream()
        print("Stream result:", result)

    except RuntimeError as error:
        print("Streaming error:", error)


if __name__ == "__main__":
    asyncio.run(main())
