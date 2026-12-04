# Money-weighted return

Two ways to include deposits and withdrawals. XIRR is the annual rate that sets the investor's cash-flow net present value to zero. Modified Dietz is the one-period estimate that weights each flow by how long it was in the portfolio.

Hiring signal: you can say which return answers which question. Time-weighted return is in the main portfolio platform. This library is the money-weighted companion.

This is a focused companion to the [Investment Portfolio Management Platform](https://github.com/pruds1/Investment-Portfolio-Management-Platform). That project is the full ledger and desk. This repository isolates one skill so a reviewer can read the code and the tests in one sitting.

## Run the tests

```bash
python -m pip install -e ".[dev]"
pytest
```

Synthetic inputs only. Not investment, tax, or trading advice.
