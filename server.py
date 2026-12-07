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
    # TODO: вернуть все задачи в формате JSON
    pass


async def get_task(request):
    # TODO: извлечь ID из URL
    # TODO: найти задачу
    # TODO: вернуть задачу или ошибку 404
    pass


async def create_task(request):
    # TODO: получить JSON из запроса
    # TODO: создать задачу
    # TODO: добавить ее в TASKS
    # TODO: вернуть созданную задачу со статусом 201
    pass


async def delayed_response(request):
    # TODO: получить количество секунд из URL
    # TODO: асинхронно подождать
    # TODO: вернуть JSON с результатом
    pass

app = web.Application()

app.add_routes([
    web.get("/tasks", get_tasks),
    web.get("tasks/{task_id}", get_tasks),
    web.post("tasks/", create_task),
    web.get("delay/{seconds}", delayed_response)
])

if __name__ == "__main__":
    web.run_app(app, host="127.0.0.1", port=8000)