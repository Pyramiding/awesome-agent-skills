import unittest

if __package__:
    from .demo import publish, repair, repeat, run
else:
    from demo import publish, repair, repeat, run


class HarnessTest(unittest.TestCase):
    def test_repairs_boundary_error(self):
        status, trace = run(repair)
        self.assertEqual(status, "passed")
        self.assertEqual(
            [step.result for step in trace],
            ["observed", "check_threshold_and_order", "accepted"],
        )
        self.assertEqual(trace[-1].value, ("B", "C"))

    def test_budget_includes_reads_and_retries(self):
        status, trace = run(repair, budget=2)
        self.assertEqual((status, len(trace)), ("budget_exhausted", 2))
        self.assertEqual(trace[-1].value, ("C",))

    def test_stuck_policy_stops(self):
        status, trace = run(repeat)
        self.assertEqual((status, len(trace)), ("budget_exhausted", 3))

    def test_denies_unknown_action_immediately(self):
        status, trace = run(publish)
        self.assertEqual((status, len(trace)), ("blocked", 1))
        self.assertEqual(trace[0].result, "denied")

    def test_correct_guess_needs_an_observation(self):
        status, trace = run(lambda _: ("submit", ("B", "C")), budget=1)
        self.assertEqual(status, "budget_exhausted")
        self.assertEqual(trace[0].result, "missing_read")

    def test_bad_order_and_duplicates_fail(self):
        for answer in (("C", "B"), ("B", "C", "C")):
            with self.subTest(answer=answer):
                def decide(history):
                    return ("submit", answer) if history else ("read", ())

                status, trace = run(decide, budget=2)
                self.assertEqual(status, "budget_exhausted")
                self.assertEqual(trace[-1].result, "check_threshold_and_order")


if __name__ == "__main__":
    unittest.main()
