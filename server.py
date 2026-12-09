import asyncio

from aiohttp import web

TASKS = [
    {
        "id": 1,
        "title": "Изучить корутины",
        "status": "done",
        "priority": "high"
    },
    {
        "id": 2,
        "title": "Изучить Event Loop",
        "status": "in_progress",
        "priority": "high"
    },
    {
        "id": 3,
        "title": "Изучить aiohttp",
        "status": "pending",
        "priority": "medium"
    }
]




async def get_tasks(request):
    return web.json_response(TASKS)


async def get_task(request):
    task_id = request.match_info.get("task_id")
    task = next((item for item in TASKS if item["id"] == int(task_id)), None)
    if task is None:
        return web.json_response(
            {"error": f"Задача с id {task_id} не найдена"},
            status=404
        )
    else:
        return web.json_response(
            task,
            status=200
        )


async def create_task(request):
    data = await request.json()
    if isinstance(data, dict):
        for x in data.keys():
            if not isinstance(x, str):
                return web.json_response(
                    {"response": f"Некорректный формат ключей словаря"},
                    status=400
                )
        if "title" in data.keys() and "priority" in data.keys():
            TASKS.append({
                "id": len(TASKS) + 1,
                "title": data["title"],
                "status": "pending",
                "priority": data["priority"]
                          })
            return web.json_response(
                data,
                status=201
            )
        else:
            return web.json_response(
                {"response": f"Некорректный формат ключей словаря"},
                status=400
            )
    else:
        return web.json_response(
            {"response": f"Некорректный формат данных"},
            status=400
        )

async def delayed_response(request):
    seconds = request.match_info.get("seconds")
    await asyncio.sleep(int(seconds))
    return web.json_response(
        {"response": f"Завершено за {int(seconds)} секунд(ы)"},
        status=200
    )

async def patch_task(request):
    task_id = request.match_info.get("task_id")

    patched_task = next((task for task in TASKS if task["id"] == int(task_id)), None)
    data = await request.json()
    TASKS[int(patched_task["id"]) - 1]["status"] = data["status"]
    return web.json_response(
        {"response": "Успешно обновлена задача"},
        status=200
    )


app = web.Application()

app.add_routes([
    web.get("/tasks", get_tasks),
    web.get("/tasks/{task_id}", get_task),
    web.post("/tasks", create_task),
    web.get("/delay/{seconds}", delayed_response),
    web.patch("/tasks/{task_id}", patch_task)
])

if __name__ == "__main__":
    web.run_app(app, host="127.0.0.1", port=8000)