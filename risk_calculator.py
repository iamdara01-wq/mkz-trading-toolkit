
"""
MKZ Trading Toolkit v1.0
Risk Management Calculator
Licensed under the MIT License.
"""

import math

VERSION = "1.0.0"


def calculate_risk(balance, risk_percent):
    return balance * risk_percent / 100


def calculate_position_size(risk, stop_distance, point_value):
    return risk / (stop_distance * point_value)


def calculate_rr(entry, stop_loss, take_profit):
    return abs(take_profit - entry) / abs(entry - stop_loss)


def calculate_drawdown_remaining(equity, minimum_equity):
    return max(0, equity - minimum_equity)


def get_number(prompt, minimum=0, maximum=None):
    while True:
        try:
            value = float(input(prompt))
            if not math.isfinite(value):
                raise ValueError
            if value <= minimum:
                raise ValueError
            if maximum is not None and value > maximum:
                raise ValueError
            return value
        except ValueError:
            print("Please enter a valid number.")


def main():
    print("=" * 42)
    print("MKZ TRADING TOOLKIT")
    print(f"Risk Calculator | Version {VERSION}")
    print("=" * 42)

    balance = get_number("Account balance ($): ")
    equity = get_number("Current equity ($): ")
    risk_percent = get_number("Risk per trade (%): ", maximum=100)

    entry = get_number("Entry price: ")
    stop_loss = get_number("Stop-loss price: ")
    take_profit = get_number("Take-profit price: ")

    if not (
        stop_loss < entry < take_profit
        or take_profit < entry < stop_loss
    ):
        print("Invalid stop-loss or take-profit placement.")
        return

    point_value = get_number(
        "USD value of a 1.0 price move per lot/unit: "
    )

    minimum_equity = get_number(
        "Minimum permitted account equity ($): "
    )

    risk = calculate_risk(balance, risk_percent)
    stop_distance = abs(entry - stop_loss)

    position_size = calculate_position_size(
        risk, stop_distance, point_value
    )

    rr = calculate_rr(entry, stop_loss, take_profit)
    potential_profit = risk * rr

    remaining = calculate_drawdown_remaining(
        equity, minimum_equity
    )

    print("\n--- TRADE ANALYSIS ---")
    print(f"Account balance: ${balance:,.2f}")
    print(f"Risk amount: ${risk:,.2f}")
    print(f"Position size: {position_size:.6f}")
    print(f"Risk-to-reward: 1:{rr:.2f}")
    print(f"Potential profit: ${potential_profit:,.2f}")
    print(f"Potential loss: ${risk:,.2f}")
    print(f"Remaining drawdown: ${remaining:,.2f}")

    if risk >= remaining:
        print("\nWARNING: Trade risks breaching drawdown.")
    elif risk >= remaining * 0.5:
        print("\nWARNING: High drawdown exposure.")
    else:
        print("\nRisk is within the entered equity limit.")

    print("\nEducational use only.")
    print("Verify broker specifications before trading.")


if __name__ == "__main__":
    main()
