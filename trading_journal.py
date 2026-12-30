
"""
MKZ Trading Toolkit
Trading Journal v1.0.0
Licensed under the MIT License.
"""

import csv
import math
from datetime import datetime
from pathlib import Path

JOURNAL = Path.home() / ".mkz_trading_toolkit" / "journal.csv"

FIELDS = [
    "date",
    "instrument",
    "direction",
    "entry",
    "stop_loss",
    "take_profit",
    "risk",
    "net_pnl",
    "setup",
    "notes"
]


def get_number(prompt, positive=False):
    while True:
        try:
            value = float(input(prompt))

            if not math.isfinite(value):
                raise ValueError

            if positive and value <= 0:
                raise ValueError

            return value

        except ValueError:
            print("Enter a valid number.")


def add_trade():
    instrument = input("Instrument: ").strip().upper()

    if not instrument:
        print("Instrument is required.")
        return

    direction = input("Buy or Sell: ").strip().lower()

    if direction not in ("buy", "sell"):
        print("Invalid trade direction.")
        return

    entry = get_number("Entry price: ", True)
    stop = get_number("Stop-loss price: ", True)
    target = get_number("Take-profit price: ", True)

    if direction == "buy" and not stop < entry < target:
        print("Invalid buy trade levels.")
        return

    if direction == "sell" and not target < entry < stop:
        print("Invalid sell trade levels.")
        return

    trade = {
        "date": datetime.now().astimezone().isoformat(),
        "instrument": instrument,
        "direction": direction,
        "entry": entry,
        "stop_loss": stop,
        "take_profit": target,
        "risk": get_number("Planned risk ($): ", True),
        "net_pnl": get_number("Closed net P&L ($): "),
        "setup": input("Setup name: ").strip(),
        "notes": input("Trade notes: ").strip()
    }

    JOURNAL.parent.mkdir(parents=True, exist_ok=True)

    new_file = (
        not JOURNAL.exists()
        or JOURNAL.stat().st_size == 0
    )

    with JOURNAL.open(
        "a", newline="", encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)

        if new_file:
            writer.writeheader()

        writer.writerow(trade)

    print("\nTrade successfully recorded.")


def load_trades():
    if not JOURNAL.exists():
        return []

    with JOURNAL.open(
        "r", newline="", encoding="utf-8"
    ) as file:
        return list(csv.DictReader(file))


def view_trades():
    trades = load_trades()

    if not trades:
        print("No trades recorded.")
        return

    for index, trade in enumerate(trades, 1):
        print(
            f"{index}. {trade['date']} | "
            f"{trade['instrument']} | "
            f"{trade['direction'].upper()} | "
            f"P&L: ${float(trade['net_pnl']):,.2f}"
        )


def show_summary():
    trades = load_trades()

    if not trades:
        print("No trades recorded.")
        return

    results = [
        float(trade["net_pnl"]) for trade in trades
    ]

    wins = sum(x > 0 for x in results)
    losses = sum(x < 0 for x in results)
    breakeven = sum(x == 0 for x in results)

    print("\n--- JOURNAL SUMMARY ---")
    print(f"Total trades: {len(results)}")
    print(f"Wins: {wins}")
    print(f"Losses: {losses}")
    print(f"Breakeven: {breakeven}")
    print(f"Win rate: {wins / len(results) * 100:.2f}%")
    print(f"Net profit: ${sum(results):,.2f}")


def main():
    while True:
        print("\n" + "=" * 40)
        print("MKZ TRADING JOURNAL v1.0")
        print("=" * 40)
        print("1. Record a closed trade")
        print("2. View trading history")
        print("3. Performance summary")
        print("4. Show journal location")
        print("5. Exit")

        choice = input("Select option: ").strip()

        try:
            if choice == "1":
                add_trade()
            elif choice == "2":
                view_trades()
            elif choice == "3":
                show_summary()
            elif choice == "4":
                print(JOURNAL)
            elif choice == "5":
                break
            else:
                print("Invalid option.")

        except (OSError, ValueError, KeyError) as error:
            print(f"Journal error: {error}")


if __name__ == "__main__":
    main()
