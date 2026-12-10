"""The fallback rule computes in a pool worker, not under a second pool.

`corpus --write` renders the generated blocks in a process pool.  One of those
blocks asks the sandbox planner for its fallback report, and `fallback_rows`
opened a pool of its own -- which a daemonic worker may not do -- so the whole
report died with `BrokenProcessPool` and the corpus could not be regenerated
(10 December 2026).

*Created 10 December 2026 (the corpus sweep).*
"""

from __future__ import annotations

import unittest
from unittest import mock

from glm_universal.sandbox import planner as P


class TheWorkerGuard(unittest.TestCase):

    def test_the_main_process_is_not_a_worker(self):
        self.assertFalse(P.in_worker())

    def test_a_worker_takes_its_rows_here_and_opens_no_pool(self):
        seen = []

        def row(index):
            seen.append(index)
            return {"id": index}

        with mock.patch.object(P, "fallback_jobs", return_value=4), \
             mock.patch.object(P, "in_worker", return_value=True), \
             mock.patch.object(P, "fallback_row", side_effect=row), \
             mock.patch("concurrent.futures.ProcessPoolExecutor") as pool:
            rows = P.fallback_rows.__wrapped__()

        pool.assert_not_called()
        self.assertEqual([{"id": i} for i in seen], list(rows))
        self.assertEqual(len(seen), len(rows))
        self.assertEqual(sorted(seen), list(range(len(seen))))


if __name__ == "__main__":
    unittest.main()
