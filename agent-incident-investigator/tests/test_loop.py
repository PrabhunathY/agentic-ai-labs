import unittest
from types import SimpleNamespace as NS

from agent.loop import run_agent, run_tool


def fake_model(*responses):
    replies = iter(responses)
    return lambda messages, specs: next(replies)


class LoopTest(unittest.TestCase):
    def test_tool_then_answer(self):
        call = NS(type="tool_use", id="1", name="get_metrics", input={"service": "payment-api"})
        model = fake_model(
            NS(stop_reason="tool_use", content=[call]),
            NS(stop_reason="end_turn", content=[NS(type="text", text="done")]))
        self.assertEqual(run_agent("x", model, lambda *a: False), "done")

    def test_rejected_rollback_is_not_run(self):
        out, failed = run_tool("rollback", {}, lambda *a: False)
        self.assertTrue(failed)
        self.assertIn("rejected", out)


if __name__ == "__main__":
    unittest.main()
