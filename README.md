
# MKZ Trading Toolkit

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Python](https://img.shields.io/badge/python-3.12-blue)
![Tests](https://github.com/iamdara01-wq/mkz-trading-toolkit/actions/workflows/tests.yml/badge.svg)

An open-source Python toolkit designed to help traders manage risk, monitor drawdown, analyse performance and maintain trading records.

## Features

### Risk Management Calculator
- Percentage-based risk calculations
- Position sizing
- Risk-to-reward ratios
- Potential profit and loss
- Drawdown exposure warnings

### Prop Firm Drawdown Tracker
- Daily loss limits
- Maximum drawdown calculations
- Static and trailing drawdown models
- Remaining risk allowance
- Account threshold warnings

### Trading Performance Analyser
- Win rate
- Profit factor
- Net profit
- Average wins and losses
- Trade expectancy
- Maximum realised drawdown

### Trading Journal
- Record closed trades
- Save trading history locally
- Record setups and trade notes
- Review performance summaries
- Persistent CSV storage

## Installation

Requirements:
- Python 3.12
- Git (optional)

Clone the repository:

```bash
git clone https://github.com/iamdara01-wq/mkz-trading-toolkit.git
cd mkz-trading-toolkit
```

No external Python packages are required.

## Usage

Launch the toolkit:

```bash
python main.py
```

Select a module from the application menu.

## Example

For a hypothetical $10,000 account:

- Risk percentage: 1%
- Planned risk: $100
- Risk-to-reward ratio: 1:3
- Potential gross profit: $300

Actual results depend on execution, fees, slippage and instrument specifications.

## Project Structure

```text
mkz-trading-toolkit/
├── main.py
├── risk_calculator.py
├── drawdown_tracker.py
├── performance_analyser.py
├── trading_journal.py
├── test_toolkit.py
├── README.md
└── LICENSE
```

## Automated Testing

Run the test suite locally:

```bash
python -m unittest discover -v
```

The initial GitHub Actions build successfully passed all 14 unit tests using Python 3.12.

Additional testing and validation are planned.

## Privacy

Trading journal records are stored locally in the user's home directory.

The toolkit does not require broker credentials, API keys or trading account access.

## Roadmap

- [x] Risk management calculator
- [x] Drawdown tracker
- [x] Performance analyser
- [x] Trading journal
- [x] Unified application launcher
- [x] Initial automated testing
- [ ] Graphical user interface
- [ ] CSV trade history imports
- [ ] Expanded instrument support
- [ ] Improved drawdown models
- [ ] Extended test coverage

## Contributing

Contributions, bug reports and feature suggestions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Implement and test your changes.
4. Submit a pull request.

## Limitations

This toolkit uses manual inputs and simplified financial models.

It does not automatically monitor live accounts, execute trades or guarantee compliance with prop firm rules.

Position sizing requires accurate instrument specifications and does not automatically account for all trading costs.

## Disclaimer

This software is provided for educational and informational purposes only. It does not constitute financial advice.

Users are responsible for verifying calculations and applicable trading rules.

## Licence

Released under the MIT License.

## Maintainer

GitHub: https://github.com/iamdara01-wq

Developed and maintained as an independent open-source project.
