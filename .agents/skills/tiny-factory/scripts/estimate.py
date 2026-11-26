"""Estimate Tiny Factory usage. All token quantities are in thousands."""

import argparse
import json
from decimal import Decimal


D = Decimal
EFFORT = {name: D(value) for name, value in (
    ("low", "0.5"), ("medium", "0.75"), ("high", "1"),
    ("xhigh", "1.5"), ("max", "2.5"),
)}
# Pricing labels from the user's 2026-11-23 worksheet, not runner IDs.
RATES = {
    "6.2-astra": (8, 40), "6.2-sol": (2, 10),
    "6.1-terra": (1, 5), "6.1-sol": (2, 10),
    "6-luna": (D("0.10"), D("0.50")), "6-astra": (10, 50),
    "6-sol": (2, 10),
}


def seat(value):
    label, sep, effort = value.rpartition(":")
    if not sep or not label or effort not in EFFORT:
        raise argparse.ArgumentTypeError("use price-label:effort, e.g. 6.2-sol:high")
    return label, EFFORT[effort]


def request(label, inputs, outputs):
    cost = None
    if label in RATES:
        input_rate, output_rate = RATES[label]
        if inputs > 272:
            input_rate *= 2
            output_rate *= D("1.5")
        cost = (inputs * input_rate + outputs * output_rate) / 1000
    return {"input_k": inputs, "output_k": outputs, "total_k": inputs + outputs,
            "usd": cost}


def total(rows):
    return {key: None if any(row[key] is None for row in rows)
            else sum(row[key] for row in rows) for key in rows[0]}


def estimate(reading, lead, members):
    n = len(members)
    label, effort = lead
    solo = request(label, 30 + n * reading, (6 + D("0.1") * n * reading) * effort)
    coordination = request(label, 30 + 3 * n, (6 + D("1.5") * n) * effort)
    reprompt = request(label, 3, D("1.5") * effort)
    seats = [request(model, D("1.1") * reading, D("0.1") * reading * level)
             for model, level in members]
    return {
        "price_source": "User worksheet 2026-11-23, uncached standard API estimate",
        "solo": solo, "factory": total([coordination, *seats]),
        "solo_exceeds_worksheet_single_request_limit":
            solo["input_k"] > 922 or solo["output_k"] > 128,
        "factory_lead": coordination, "member_runs": seats, "lead_reprompt": reprompt,
        "increment_per_retry_by_seat": [total([reprompt, row]) for row in seats],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reading", type=int, choices=range(20, 201, 10), default=60)
    parser.add_argument("--lead", type=seat, required=True)
    parser.add_argument("--members", type=seat, nargs="+", required=True)
    args = parser.parse_args()
    if len(args.members) not in (3, 4, 5):
        parser.error("choose 3, 4 or 5 members")
    result = estimate(args.reading, args.lead, args.members)
    print(json.dumps(result, indent=2, default=float))


if __name__ == "__main__":
    main()
