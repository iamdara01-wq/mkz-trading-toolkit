
"""
MKZ Trading Toolkit v1.0.0
Unified Application Launcher
Licensed under the MIT License.
"""

import risk_calculator
import drawdown_tracker
import performance_analyser
import trading_journal

VERSION = "1.0.0"

MODULES = {
    "1": risk_calculator.main,
    "2": drawdown_tracker.main,
    "3": performance_analyser.main,
    "4": trading_journal.main
}


def show_menu():
    print("\n" + "=" * 50)
    print("          MKZ TRADING TOOLKIT")
    print(f"               Version {VERSION}")
    print("=" * 50)
    print("1. Risk Management Calculator")
    print("2. Prop Firm Drawdown Tracker")
    print("3. Trading Performance Analyser")
    print("4. Trading Journal")
    print("5. About")
    print("0. Exit")
    print("=" * 50)


def about():
    print("\nMKZ Trading Toolkit")
    print(f"Version: {VERSION}")
    print("Licence: MIT")
    print("Language: Python")
    print("Open-source trading utilities.")
    print("No external dependencies required.")
    print("Designed for educational use.")
    print(
        "GitHub: https://github.com/"
        "iamdara01-wq/mkz-trading-toolkit"
    )


def main():
    while True:
        show_menu()

        try:
            choice = input("Select an option: ").strip()

            if choice == "0":
                print("Thank you for using MKZ Trading Toolkit.")
                break

            elif choice == "5":
                about()

            elif choice in MODULES:
                MODULES[choice]()

            else:
                print("Invalid option. Please try again.")

        except (KeyboardInterrupt, EOFError):
            print("\nSession ended.")
            break

        except (ValueError, OSError, ArithmeticError) as error:
            print(f"\nApplication error: {error}")


if __name__ == "__main__":
    main()
