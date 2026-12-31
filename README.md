# Citation Report Builder

Turns claims plus sources into a cited Markdown report, flags uncited claims, and gates publishing behind explicit approval.

Part of Prat's research/data agent series (batch A4, 2026-12-30). Mock LLM/corpus
by default: everything runs offline with the Python standard library only.
Outward actions (alerts, publishing) are approval-gated where present, and
every run emits an `audit` trail in its output.

## Run

```bash
python3 main.py --demo
python3 -m unittest discover -s tests -v
```

## Sample output (real run, 2026-12-30)

```
# Deep sleep notes

- Deep sleep current is in microamps[1]
- Wake sources include timer and GPIO[1][2]
- It definitely lasts a year

## Sources
1. ESP32 datasheet (mock) — mock://datasheet
2. Wakeup guide (mock) — mock://guide

{
  "coverage": 0.667,
  "uncited": [
    "It definitely lasts a year"
  ],
  "publish": {
    "status": "pending_approval",
    "audit": [
      "publish blocked: approval required"
    ]
  },
  "audit": [
    "2 sources cited",
    "coverage=0.667"
  ]
}
```

## Files

- `citation_report_builder.py` — core logic
- `main.py` — CLI
- `sample_claims.json` — sample input
- `tests/test_citation_report_builder.py` — unit tests (7 passing)
- `REPORT.md` — build report
