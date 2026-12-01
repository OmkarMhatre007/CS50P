# Harvard CS50P — Introduction to Programming with Python

<div align="center">

[![Course](https://img.shields.io/badge/Harvard-CS50P-A51C30?style=for-the-badge&logo=harvard&logoColor=white)](https://cs50.harvard.edu/python/)
[![Certificate](https://img.shields.io/badge/CS50P-Verified_Certificate-16A34A?style=for-the-badge&logo=harvard&logoColor=white)](https://cs50.harvard.edu/certificates/b26c2348-ea2b-4055-ab26-fe2763ad72cb)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Testing](https://img.shields.io/badge/Tested_with-pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)](https://docs.pytest.org/)
[![Quant Stack](https://img.shields.io/badge/Stack-NumPy%20%7C%20Pandas%20%7C%20yfinance-111827?style=for-the-badge)](#final-project--risk-ghost-portfolio-risk-analyzer)

**Complete coursework, lecture & shorts implementations, test-driven problem sets, and a quantitative portfolio risk CLI.**

[Final Project (`Risk Ghost`)](#final-project--risk-ghost-portfolio-risk-analyzer) · [Curriculum Matrix](#curriculum--implementation-matrix) · [Testing](#testing--verification) · [Certificate](#harvard-cs50p-certificate)

</div>

---

## Overview

This repository documents my end-to-end engineering work for **Harvard University's CS50's Introduction to Programming with Python (CS50P)**. Rather than treating problem sets as isolated scripts, every module is organized by week with:

- **Lecture implementations** tracking core language semantics and idioms
- **Shorts implementations** covering focused patterns (recursion, regex, OOP internals, file handling)
- **Problem sets & `pytest` suites** emphasizing edge-case handling, input validation, and deterministic testing
- **Capstone Final Project ([`Risk Ghost`](./project/README.md))** — a quantitative equity portfolio risk decomposition, liquidity/market-impact, and heuristic rebalancing tool built with `numpy`, `pandas`, and `yfinance`

---

## Final Project — Risk Ghost (Portfolio Risk Analyzer)

#### Project Video Demo: https://youtu.be/lsedk29AxrI?si=5419E3LZmBWH4ZK_

> **Directory:** [`./project/`](./project/) · **Detailed Documentation:** [`project/README.md`](./project/README.md) · **Video Demo:** [YouTube Walkthrough](https://youtu.be/lsedk29AxrI?si=5419E3LZmBWH4ZK_)

Most retail portfolio trackers only report **capital allocation weights**. `Risk Ghost` surfaces the **hidden covariance-driven risk** ("the Ghost"), position-level **liquidation horizon**, and **expected execution slippage** across a multi-asset portfolio.

### Quantitative Models Implemented

| Component | Mathematical Formulation / Logic | Purpose |
| :--- | :--- | :--- |
| **Euler Risk Decomposition** | $\text{RC}_i = \dfrac{w_i (\Sigma w)_i}{\sigma_p}, \quad \sigma_p = \sqrt{w^\top \Sigma w}$ | Computes exact percentage contribution of each asset to total portfolio variance; flags high-risk contributors (`Risk % - Weight % >= 10`) and top-2 concentration ($\ge 60\%$). |
| **Liquidity & Days to Exit** | $\text{Days}_i = \max\!\left(1.0,\ \dfrac{\text{Shares}_i}{0.20 \cdot \text{ADV}_i}\right)$ | Estimates liquidation time assuming a conservative $20\%$ participation rate in 60-day Average Daily Volume. |
| **Square-Root Market Impact** | $\text{Slippage}_i(\%) = 0.05 + 0.5 \cdot \sigma_i \sqrt{\dfrac{\text{Shares}_i}{\text{ADV}_i}}$ | Models execution cost scaling with asset volatility and order-size-to-ADV ratio. |
| **Bounded Risk Rebalancing** | $w_i' \propto w_i \cdot \dfrac{\text{RC}_{\text{target}}}{\max(\text{RC}_i,\ 0.25 \cdot \text{RC}_{\text{target}})}$ | One-step risk-reduction heuristic with a $4\times$ weight-expansion cap to prevent extreme over-allocation on negative-correlation / hedge positions. |
| **Drawdown & Offline Fallback** | Peak-to-trough drawdown + CSV cache (`prices.csv`, `volumes.csv`) | Tracks worst 60-day drawdown per ticker and falls back seamlessly to cached data when `yfinance` is offline. |

### Quick Start (`project/`)

```bash
cd project
pip install -r requirements.txt

# Run against default portfolio.csv or supply a custom holdings CSV
python project.py
python project.py portfolio.csv

# Run offline unit test suite (7 tests covering math, I/O, and network fallback)
pytest test_project.py
```

*Disclaimer: Built for educational and quantitative modeling practice using historical market data. Not financial advice.*

---

## Repository Architecture

```text
CS50P/
├── assets/
│   └── cs50p-certificate.png       # Rendered preview of verified CS50P certificate
├── project/                        # Final Project: Risk Ghost (Portfolio Risk Analyzer)
│   ├── project.py                  # Core risk engine, market-impact model, CLI entrypoint
│   ├── test_project.py             # Offline pytest suite (monkeypatched yfinance + tmp_path)
│   ├── portfolio.csv               # Sample multi-market portfolio input
│   ├── requirements.txt            # numpy, pandas, yfinance, pytest
│   └── README.md                   # Project architecture, math derivations, and design notes
├── week0/                          # Functions & Variables
├── week1/                          # Conditionals
├── week2/                          # Loops
├── week3/                          # Exceptions
├── week4/                          # Libraries & CLI Arguments
├── week5/                          # Unit Tests (pytest)
├── week6/                          # File I/O, CSVs & Image Processing
├── week7/                          # Regular Expressions
├── week8/                          # Object-Oriented Programming
├── week9/                          # Et Cetera (Sets, Type Hints, Generators, Recursion)
├── Omkar CS50P Certificate.pdf     # Official Harvard CS50P Certificate (PDF)
└── README.md                       # Repository documentation
```

---

## Curriculum & Implementation Matrix

| Week | Module | Lecture & Shorts Code | Problem Sets & Tests | Key Engineering Concepts |
| :---: | :--- | :--- | :--- | :--- |
| **0** | **Functions, Variables** | [`first.py`](./week0/first.py), [`hello.py`](./week0/hello.py), [`calculator.py`](./week0/calculator.py), [`discount.py`](./week0/discount.py) | [`indoor.py`](./week0/indoor.py), [`playback.py`](./week0/playback.py), [`faces.py`](./week0/faces.py), [`einstein.py`](./week0/einstein.py), [`tip.py`](./week0/tip.py) | Function decomposition, string normalization, numeric precision, CLI I/O |
| **1** | **Conditionals** | [`conditional.py`](./week1/conditional.py) | [`deep.py`](./week1/deep.py), [`bank.py`](./week1/bank.py), [`extensions.py`](./week1/extensions.py), [`interpreter.py`](./week1/interpreter.py), [`meal.py`](./week1/meal.py) | Boolean logic, `match`/`case` dispatch, MIME mapping, arithmetic parsing |
| **2** | **Loops** | [`loops.py`](./week2/loops.py), [`shorts.py`](./week2/shorts.py) | [`camel.py`](./week2/camel.py), [`coke.py`](./week2/coke.py), [`twttr.py`](./week2/twttr.py), [`plates.py`](./week2/plates.py), [`nutrition.py`](./week2/nutrition.py) | Iteration invariants, state machines, dictionary lookups, string validation |
| **3** | **Exceptions** | [`exceptions.py`](./week3/exceptions.py), [`shorts.py`](./week3/shorts.py) | [`fuel.py`](./week3/fuel.py), [`taqueria.py`](./week3/taqueria.py), [`grocery.py`](./week3/grocery.py), [`outdated.py`](./week3/outdated.py) | Defensive parsing, `ValueError`/`ZeroDivisionError`/`EOFError` handling, date normalization |
| **4** | **Libraries** | [`libraries.py`](./week4/libraries.py), [`shorts.py`](./week4/shorts.py) | [`emojize.py`](./week4/emojize.py), [`figlet.py`](./week4/figlet.py), [`adieu.py`](./week4/adieu.py), [`game.py`](./week4/game.py), [`professor.py`](./week4/professor.py), [`bitcoin.py`](./week4/bitcoin.py) | `sys.argv`, third-party packages, HTTP/JSON API integration (`requests`), RNG |
| **5** | **Unit Tests** | [`unit_tests.py`](./week5/unit_tests.py), [`test_cal.py`](./week5/test_cal.py) | [`twttr.py`](./week5/twttr.py) ([tests](./week5/test_twttr.py)), [`bank.py`](./week5/bank.py) ([tests](./week5/test_bank.py)), [`plates.py`](./week5/plates.py) ([tests](./week5/test_plates.py)), [`fuel.py`](./week5/fuel.py) ([tests](./week5/test_fuel.py)) | Test isolation, boundary assertions, `pytest.raises`, refactoring for testability |
| **6** | **File I/O** | [`file_io.py`](./week6/file_io.py), [`practice.py`](./week6/practice.py), [`shorts.py`](./week6/shorts.py) | [`lines.py`](./week6/lines.py), [`pizza.py`](./week6/pizza.py), [`scourgify.py`](./week6/scourgify.py), [`shirt.py`](./week6/shirt.py) | Context managers, `csv.DictReader`/`DictWriter`, `tabulate`, `Pillow` image compositing |
| **7** | **Regular Expressions** | [`regular_expres.py`](./week7/regular_expres.py), [`shorts.py`](./week7/shorts.py) | [`numb3rs.py`](./week7/numb3rs.py) ([tests](./week7/test_numb3rs.py)), [`watch.py`](./week7/watch.py), [`working.py`](./week7/working.py) ([tests](./week7/test_working.py)), [`um.py`](./week7/um.py) ([tests](./week7/test_um.py)), [`response.py`](./week7/response.py) | Regex capture groups, boundary anchors, IPv4 & 12h/24h validation, email verification |
| **8** | **Object-Oriented Programming** | [`oop.py`](./week8/oop.py), [`shorts.py`](./week8/shorts.py) | [`seasons.py`](./week8/seasons.py) ([tests](./week8/test_seasons.py)), [`jar.py`](./week8/jar.py) ([tests](./week8/test_jar.py)), [`shirtificate.py`](./week8/shirtificate.py) | Classes, `@property` invariants, dunder methods, `datetime`, PDF generation (`fpdf2`) |
| **9** | **Et Cetera** | [`etc.py`](./week9/etc.py), [`shorts.py`](./week9/shorts.py) | — | `set`, `global`, type hints, docstrings, `argparse`, list/dict comprehensions, generators, recursion |

---

## Testing & Verification

Automated test suites are included across **Week 5**, **Week 7**, **Week 8**, and the **Final Project**:

```bash
# Run Week 5, Week 7, and Week 8 pytest suites
pytest week5/ week7/ week8/

# Run Final Project offline verification suite
pytest -v project/test_project.py
```

---

## Harvard CS50P Certificate

Awarded to **Omkar Mangesh Mhatre** for completing **Harvard University's CS50's Introduction to Programming with Python** (all 9 problem sets and the final project, 2026).

<div align="center">

[![Harvard CS50P Certificate — Omkar Mangesh Mhatre](./assets/cs50p-certificate.png)](https://cs50.harvard.edu/certificates/b26c2348-ea2b-4055-ab26-fe2763ad72cb)

</div>

| Credential | Institution | Year | Files & Verification |
| :--- | :--- | :---: | :--- |
| **CS50's Introduction to Programming with Python (CS50P)** | Harvard University (Prof. David J. Malan) | 2026 | [Certificate PDF](./Omkar%20CS50P%20Certificate.pdf) · [Official Harvard Verification](https://cs50.harvard.edu/certificates/b26c2348-ea2b-4055-ab26-fe2763ad72cb) |

---

## Author

**Omkar Mhatre**
Computer Science & Quantitative Development Portfolio
GitHub: [@OmkarMhatre007](https://github.com/OmkarMhatre007) · Repository: [OmkarMhatre007/CS50P](https://github.com/OmkarMhatre007/CS50P)
