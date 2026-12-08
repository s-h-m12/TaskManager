import asyncio
import aiohttp
import time

async def get_tasks(session):
    async with session.get(
        "http://127.0.0.1:8000/tasks"
    ) as response:

        data = await response.json()

        return data

async def get_task(session, task_id):
    async with session.get(
        f"http://127.0.0.1:8000/tasks/{task_id}"
    ) as response:

        data = await response.json()

        return data

async def create_task(session, title, priority):
    data = {
        "title": title,
        "priority": priority
    }

    async with session.post(
        "http://127.0.0.1:8000/tasks",
        json=data
    ) as response:

        resp = await response.json()

        return resp

async def get_delayed_data(session, seconds):
    async with session.get(
            f"http://127.0.0.1:8000/delay/{seconds}"
    ) as response:

        data = await response.json()

        return data

async def main():
    async with aiohttp.ClientSession() as session:

        results = await asyncio.gather(
            get_task(session,1),
            get_task(session, 2),
            get_task(session, 3)
        )

        print(results)

        start = time.perf_counter()
        await get_delayed_data(session, 2)
        await get_delayed_data(session, 1)
        await get_delayed_data(session, 3)
        print(time.perf_counter() - start)

        start = time.perf_counter()
        results_delay = await asyncio.gather(
            get_delayed_data(session, 2),
            get_delayed_data(session, 1),
            get_delayed_data(session, 3)
        )
        print(time.perf_counter() - start)

if __name__ == "__main__":
    asyncio.run(main())