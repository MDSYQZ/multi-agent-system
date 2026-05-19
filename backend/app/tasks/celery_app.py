from celery import Celery
from dotenv import load_dotenv
import os

load_dotenv()

celery = Celery(
    "agent_tasks",
    broker=os.getenv("REDIS_URL"),
    backend=os.getenv("REDIS_URL")
)
