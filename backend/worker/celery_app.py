from celery import Celery
import os

broker = os.getenv("CELERY_BROKER", "redis://redis:6379/0")
backend = os.getenv("CELERY_BACKEND", "redis://redis:6379/1")

celery = Celery("worker", broker=broker, backend=backend)

# 🟢 Define queue padrão como "ocr" (a mesma que o worker escuta)
celery.conf.update(
    task_default_queue="ocr",
    task_queues={
        "ocr": {"exchange": "ocr", "routing_key": "ocr"},
    },
)

# 🟢 Garante que as tasks sejam registradas
import worker.tasks_vision
