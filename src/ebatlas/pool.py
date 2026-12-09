"""Run a function over many tasks in worker processes, robustly, on any platform and Python >= 3.10.

Why not a plain ProcessPoolExecutor.map:
  * `max_tasks_per_child` (recycling workers to free memory) deadlocks on Python 3.12 once the
    first worker retires (reproduced Dec 8, 2026; fine on 3.13). Instead each batch of tasks gets
    a fresh pool, which returns memory just as well.
  * One stuck task must not stall the run silently: if no result arrives for `stall_timeout`
    seconds, the tasks being worked on are reported as timed out, the workers are stopped, and
    everything else is queued again.
  * A worker that dies (out of memory, a crash in compiled code) breaks the whole pool; the
    unfinished tasks are re-run one at a time in their own process, and only a task that kills
    its own process is reported as failed.

Workers start by spawn on every platform (the macOS default), each with one math-library thread
(otherwise every worker starts its own thread pool and the machine is oversubscribed). The
calling script needs an `if __name__ == "__main__":` guard.
"""
from __future__ import annotations

import os
from collections import deque

THREAD_VARS = ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
               "NUMEXPR_NUM_THREADS")


def _stop(ex):
    """Shut an executor down without waiting for stuck workers."""
    procs = list(getattr(ex, "_processes", {}).values())
    ex.shutdown(wait=False, cancel_futures=True)
    for p in procs:
        if p.is_alive():
            p.terminate()
    for p in procs:
        p.join(timeout=5)


def run_pool(fn, tasks, workers=2, batch=None, stall_timeout=900.0, on_result=None, on_failure=None,
             progress_every=100, total=None, log=print):
    """Call fn(task) for every task in `workers` processes; returns nothing (use the callbacks).

    on_result(task, result): each result as it arrives (any order).
    on_failure(task, reason): a task that timed out, raised, or killed its worker process.
    batch: tasks per pool (default 50 per worker); a fresh pool per batch frees memory.
    When a worker dies the pool breaks and every unfinished task in it fails with it; those are
    re-run one at a time in their own process, so only the task that kills its process is reported.
    """
    import multiprocessing as mp
    from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait
    from concurrent.futures.process import BrokenProcessPool

    batch = batch or max(1, workers) * 50
    total = total if total is not None else len(tasks)
    queue = deque(tasks)
    suspects = deque()                  # tasks from a pool that broke: re-run alone
    n_done = [0]

    def tick():
        n_done[0] += 1
        if progress_every and n_done[0] % progress_every == 0:
            log(f"  {n_done[0]}/{total}")

    def fail(t, why):
        if on_failure:
            on_failure(t, why)
        tick()

    saved = {v: os.environ.get(v) for v in THREAD_VARS}
    for v in THREAD_VARS:                                 # inherited by the spawned workers
        os.environ[v] = "1"
    try:
        while queue or suspects:
            alone = bool(suspects)
            part = [suspects.popleft()] if alone else [queue.popleft() for _ in range(min(batch, len(queue)))]
            ex = ProcessPoolExecutor(max_workers=1 if alone else workers, mp_context=mp.get_context("spawn"))
            futs = {ex.submit(fn, t): t for t in part}
            pending = set(futs)
            try:
                while pending:
                    done, pending = wait(pending, timeout=stall_timeout, return_when=FIRST_COMPLETED)
                    if not done:                          # nothing finished for stall_timeout seconds
                        running = [f for f in pending if f.running()]
                        for f in running:
                            fail(futs[f], f"timeout: no result in {stall_timeout:.0f} s")
                        rest = [futs[f] for f in pending if f not in running]
                        queue.extendleft(reversed(rest))
                        log(f"  stalled for {stall_timeout:.0f} s: gave up on {len(running)} task(s), "
                            f"requeued {len(rest)}")
                        break
                    for f in done:
                        t = futs[f]
                        try:
                            r = f.result()
                        except BrokenProcessPool:
                            if alone:
                                fail(t, "worker process died")
                            else:
                                suspects.append(t)
                            continue
                        except Exception as exc:          # fn raised; report, keep going
                            fail(t, f"{type(exc).__name__}: {exc}")
                            continue
                        if on_result:
                            on_result(t, r)
                        tick()
            finally:
                _stop(ex)
    finally:
        for v, old in saved.items():
            if old is None:
                os.environ.pop(v, None)
            else:
                os.environ[v] = old


def _test_work(task):
    """Worker for tests/test_pool.py: sleeps, raises or kills its process on request."""
    import time
    if task.get("die"):
        os._exit(1)
    if task.get("raise"):
        raise ValueError("asked to fail")
    time.sleep(task.get("sleep", 0.0))
    return task["x"] * 2