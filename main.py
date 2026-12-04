"""Flag helpdesk tickets reassigned too many times from a CSV.

Usage: python3 main.py sample-tickets.csv
The CSV holds: ticket_id, subject, reassignments, current_agent. A
ticket reassigned 3 or more times is PING-PONG (passed between agents
instead of being resolved); anything fewer is OK. Tickets are listed
most reassignments first. Rows with a non-numeric count are reported
and skipped.
"""
import argparse
import csv
import sys

PING_PONG_THRESHOLD = 3


def load_tickets(path):
    tickets = []
    skipped = 0
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try:
                count = int(row["reassignments"])
            except (KeyError, TypeError, ValueError):
                skipped += 1
                continue
            tickets.append({
                "ticket_id": row["ticket_id"], "subject": row["subject"],
                "reassignments": count, "current_agent": row["current_agent"],
            })
    return tickets, skipped


def status(count):
    return "PING-PONG" if count >= PING_PONG_THRESHOLD else "OK"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", help="tickets CSV file")
    args = parser.parse_args(argv)
    tickets, skipped = load_tickets(args.path)
    print(f"Ticket reassignment check: {len(tickets)} tickets")
    for ticket in sorted(tickets, key=lambda t: (-t["reassignments"], t["ticket_id"])):
        print(f"{ticket['ticket_id']} {ticket['subject']}: "
              f"{ticket['reassignments']} reassignments (agent: {ticket['current_agent']})"
              f" - {status(ticket['reassignments'])}")
    ping_pong = sum(1 for t in tickets if status(t["reassignments"]) == "PING-PONG")
    print(f"{ping_pong} ticket(s) ping-ponged {PING_PONG_THRESHOLD} or more times.")
    if skipped:
        print(f"Skipped {skipped} row(s) with an unreadable count.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
