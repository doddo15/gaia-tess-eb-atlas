"""The worker pool behind 09 --workers: no deadlock when pools turn over (Python 3.12), a stall
guard, and recovery from workers that die."""
from ebatlas.pool import _test_work, run_pool


def _run(tasks, **kw):
    got, failed = {}, {}
    run_pool(_test_work, tasks, on_result=lambda t, r: got.__setitem__(t["x"], r),
             on_failure=lambda t, why: failed.__setitem__(t["x"], why), progress_every=0, **kw)
    return got, failed


def test_many_tasks_across_several_pools_all_finish():
    got, failed = _run([{"x": i} for i in range(60)], workers=3, batch=8, stall_timeout=60)
    assert got == {i: 2 * i for i in range(60)} and failed == {}


def test_a_stuck_task_is_reported_and_the_rest_finish():
    tasks = [{"x": i} for i in range(8)] + [{"x": 99, "sleep": 60}]
    got, failed = _run(tasks, workers=2, stall_timeout=3)
    assert set(got) == set(range(8)) and list(failed) == [99] and failed[99].startswith("timeout")


def test_worker_death_and_exceptions():
    tasks = [{"x": i} for i in range(6)] + [{"x": 50, "die": True}, {"x": 60, "raise": True}]
    got, failed = _run(tasks, workers=2, stall_timeout=30)
    assert set(got) == set(range(6))
    assert failed[50] == "worker process died" and failed[60].startswith("ValueError")