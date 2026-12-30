
"""
MKZ Trading Toolkit
Trading Performance Analyser v1.0.0
Licensed under the MIT License.
"""

import math


def analyse_trades(trades):
    if not trades:
        raise ValueError("No trades recorded.")

    if not all(math.isfinite(x) for x in trades):
        raise ValueError("Invalid trade values.")

    wins = [x for x in trades if x > 0]
    losses = [x for x in trades if x < 0]

    total = len(trades)
    gross_profit = sum(wins)
    gross_loss = abs(sum(losses))
    net_profit = sum(trades)

    equity = 0
    peak = 0
    max_drawdown = 0

    for trade in trades:
        equity += trade
        peak = max(peak, equity)
        max_drawdown = max(
            max_drawdown, peak - equity
        )

    return {
        "total_trades": total,
        "wins": len(wins),
        "losses": len(losses),
        "breakeven": trades.count(0),
        "win_rate": len(wins) / total * 100,
        "gross_profit": gross_profit,
        "gross_loss": gross_loss,
        "net_profit": net_profit,
        "average_win": (
            gross_profit / len(wins) if wins else 0
        ),
        "average_loss": (
            gross_loss / len(losses) if losses else 0
        ),
        "profit_factor": (
            gross_profit / gross_loss
            if gross_loss
            else float("inf") if gross_profit else None
        ),
        "expectancy": net_profit / total,
        "max_drawdown": max_drawdown
    }


def main():
    print("=" * 45)
    print("MKZ TRADING TOOLKIT")
    print("Performance Analyser v1.0.0")
    print("=" * 45)

    print("Enter closed trade P&L in chronological order.")
    print("Include commissions and fees.")
    print("Type 'done' to generate your report.")

    trades = []

    while True:
        value = input(
            f"Trade {len(trades) + 1} ($): "
        ).strip()

        if value.lower() == "done":
            break

        try:
            trade = float(value)

            if not math.isfinite(trade):
                raise ValueError

            trades.append(trade)

        except ValueError:
            print("Enter a valid profit or loss.")

    if not trades:
        print("No trades recorded.")
        return

    r = analyse_trades(trades)

    print("\n--- PERFORMANCE REPORT ---")
    print(f"Total trades: {r['total_trades']}")
    print(f"Winning trades: {r['wins']}")
    print(f"Losing trades: {r['losses']}")
    print(f"Breakeven trades: {r['breakeven']}")
    print(f"Win rate: {r['win_rate']:.2f}%")
    print(f"Gross profit: ${r['gross_profit']:,.2f}")
    print(f"Gross loss: ${r['gross_loss']:,.2f}")
    print(f"Net profit: ${r['net_profit']:,.2f}")
    print(f"Average win: ${r['average_win']:,.2f}")
    print(f"Average loss: ${r['average_loss']:,.2f}")

    pf = r["profit_factor"]

    if pf is None:
        print("Profit factor: Undefined")
    else:
        print(f"Profit factor: {pf:.2f}")

    print(f"Expectancy: ${r['expectancy']:,.2f}")
    print(f"Maximum drawdown: ${r['max_drawdown']:,.2f}")

    print("\nHistorical results do not guarantee future returns.")


if __name__ == "__main__":
    main()
