# helpdesk-ticket-reassignment-tracker

Flag helpdesk tickets reassigned 3 or more times (ping-ponged between agents), most first.

Sample input is included (sample-tickets.csv).

## How to run

```sh
python3 main.py sample-tickets.csv
```

## Example output

```
Ticket reassignment check: 6 tickets
T-105 VPN drops every hour: 5 reassignments (agent: usman.ali) - PING-PONG
T-101 Printer not printing: 4 reassignments (agent: ali.ahmed) - PING-PONG
T-103 Outlook will not open: 3 reassignments (agent: bilal.hussain) - PING-PONG
T-106 Password reset: 2 reassignments (agent: danish.iqbal) - OK
T-102 Wi-Fi keeps dropping: 1 reassignments (agent: sara.khan) - OK
T-104 New laptop setup: 0 reassignments (agent: hina.raza) - OK
3 ticket(s) ping-ponged 3 or more times.
```

Standard library only. Run the tests with `python3 -m unittest discover`.
