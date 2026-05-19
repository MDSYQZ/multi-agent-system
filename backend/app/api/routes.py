from fastapi import APIRouter
from app.tasks.agent_task import execute_agent_task

router = APIRouter()

@router.post("/task")
def create_task(data: dict):

    task = data.get("task")

    celery_task = execute_agent_task.delay(task)

    return {
        "task_id": celery_task.id,
        "status": "submitted"
    }
