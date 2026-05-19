from app.tasks.celery_app import celery
from app.core.orchestrator import Orchestrator

@celery.task
def execute_agent_task(task_text):

    orchestrator = Orchestrator()

    result = orchestrator.run(task_text)

    return result
