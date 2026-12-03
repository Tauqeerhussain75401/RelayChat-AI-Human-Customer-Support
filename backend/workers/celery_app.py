from celery import Celery

from relaychat.core.config import get_settings

settings = get_settings()

celery = Celery("relaychat", broker=settings.redis_url, backend=settings.redis_url)
celery.conf.update(task_acks_late=True, task_reject_on_worker_lost=True, timezone="UTC")


@celery.task(name="relaychat.ping")
def ping() -> str:
    return "pong"
