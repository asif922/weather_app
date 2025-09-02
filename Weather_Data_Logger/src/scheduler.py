import schedule
import time
import traceback
from typing import Callable

def _safe_job(job_fn: Callable[[], None]) -> None:
    try:
        job_fn()
    except Exception:
        traceback.print_exc()

def run_every(minutes: int, job_fn: Callable[[], None]) -> None:
    schedule.every(minutes).minutes.do(_safe_job, job_fn)
    print(f"Scheduler: running job every {minutes} minute(s). Press Ctrl+C to stop.")
    while True:
        schedule.run_pending()
        time.sleep(1)

