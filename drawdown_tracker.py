
"""
MKZ Trading Toolkit
Prop Firm Drawdown Tracker v1.0.0
Licensed under the MIT License.
"""

import math

VERSION = "1.0.0"


def calculate_drawdown(
    initial_balance,
    current_equity,
    daily_reference,
    peak_equity,
    daily_limit,
    maximum_limit,
    trailing=False
):
    daily_allowance = daily_reference * daily_limit / 100
    maximum_allowance = initial_balance * maximum_limit / 100

    daily_floor = daily_reference - daily_allowance

    if trailing:
        overall_floor = peak_equity - maximum_allowance
    else:
        overall_floor = initial_balance - maximum_allowance

    daily_remaining = current_equity - daily_floor
    overall_remaining = current_equity - overall_floor

    available_risk = max(
        0, min(daily_remaining, overall_remaining)
    )

    return {
        "daily_floor": daily_floor,
        "overall_floor": overall_floor,
        "daily_remaining": daily_remaining,
        "overall_remaining": overall_remaining,
        "available_risk": available_risk,
        "daily_breach": daily_remaining <= 0,
        "overall_breach": overall_remaining <= 0
    }


def get_number(prompt, maximum=None):
    while True:
        try:
            value = float(input(prompt))

            if not math.isfinite(value) or value <= 0:
                raise ValueError

            if maximum is not None and value > maximum:
                raise ValueError

            return value

        except ValueError:
            print("Please enter a valid positive number.")


def main():
    print("=" * 45)
    print("MKZ TRADING TOOLKIT")
    print(f"Drawdown Tracker | Version {VERSION}")
    print("=" * 45)

    initial_balance = get_number(
        "Initial account balance ($): "
    )

    current_equity = get_number(
        "Current account equity ($): "
    )

    daily_reference = get_number(
        "Daily reference balance or equity ($): "
    )

    daily_limit = get_number(
        "Daily loss limit (%): ", maximum=100
    )

    maximum_limit = get_number(
        "Maximum drawdown (%): ", maximum=100
    )

    print("\nDrawdown type:")
    print("1. Static")
    print("2. Trailing")

    while True:
        mode = input("Select 1 or 2: ").strip()

        if mode in ("1", "2"):
            break

        print("Invalid selection.")

    trailing = mode == "2"

    peak_equity = initial_balance

    if trailing:
        while True:
            peak_equity = get_number(
                "Highest recorded equity ($): "
            )

            if peak_equity >= max(
                initial_balance, current_equity
            ):
                break

            print("Peak equity cannot be below current or initial equity.")

    result = calculate_drawdown(
        initial_balance,
        current_equity,
        daily_reference,
        peak_equity,
        daily_limit,
        maximum_limit,
        trailing
    )

    print("\n" + "=" * 45)
    print("ACCOUNT RISK REPORT")
    print("=" * 45)

    print(f"Initial balance: ${initial_balance:,.2f}")
    print(f"Current equity: ${current_equity:,.2f}")
    print(f"Daily equity floor: ${result['daily_floor']:,.2f}")
    print(f"Overall equity floor: ${result['overall_floor']:,.2f}")
    print(f"Daily allowance remaining: ${result['daily_remaining']:,.2f}")
    print(f"Overall allowance remaining: ${result['overall_remaining']:,.2f}")
    print(f"Available risk: ${result['available_risk']:,.2f}")

    if result["daily_breach"]:
        print("\nCRITICAL: Daily loss threshold reached.")

    if result["overall_breach"]:
        print("\nCRITICAL: Overall drawdown threshold reached.")

    if not result["daily_breach"] and not result["overall_breach"]:
        print("\nSTATUS: Within entered drawdown limits.")

        planned_risk = get_number(
            "\nPlanned trade risk ($): "
        )

        remaining_after_loss = (
            result["available_risk"] - planned_risk
        )

        print(
            f"Allowance after potential loss: "
            f"${remaining_after_loss:,.2f}"
        )

        if remaining_after_loss <= 0:
            print("CRITICAL: Planned risk reaches or exceeds limit.")

        elif planned_risk >= result["available_risk"] * 0.5:
            print("WARNING: High drawdown exposure.")

        else:
            print("Planned risk is within entered limits.")

    print("\nEducational use only.")
    print("Always verify your prop firm's official rules.")
    print("Allow additional room for fees and slippage.")


if __name__ == "__main__":
    main()
