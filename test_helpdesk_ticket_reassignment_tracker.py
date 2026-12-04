import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import unittest
from main import load_tickets, status


class TestHelpdeskTicketReassignmentTracker(unittest.TestCase):
    def test_three_reassignments_is_ping_pong(self):
        self.assertEqual(status(3), "PING-PONG")

    def test_two_reassignments_is_ok(self):
        self.assertEqual(status(2), "OK")

    def test_zero_reassignments_is_ok(self):
        self.assertEqual(status(0), "OK")

    def test_tickets_sorted_most_first(self):
        import tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
            f.write("ticket_id,subject,reassignments,current_agent\n"
                    "T-1,Low,1,a\nT-2,High,5,b\nT-3,Mid,3,c\n")
            path = f.name
        tickets, _ = load_tickets(path)
        ordered = [t["ticket_id"] for t in sorted(tickets, key=lambda t: -t["reassignments"])]
        self.assertEqual(ordered, ["T-2", "T-3", "T-1"])
        os.unlink(path)

    def test_invalid_count_row_skipped(self):
        import tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
            f.write("ticket_id,subject,reassignments,current_agent\nT-1,Bad,many,a\nT-2,Good,1,b\n")
            path = f.name
        tickets, skipped = load_tickets(path)
        self.assertEqual(len(tickets), 1)
        self.assertEqual(skipped, 1)
        os.unlink(path)


if __name__ == "__main__":
    unittest.main()
