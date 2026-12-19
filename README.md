# Real Options Analysis

Hands-on Python implementations and Jupyter notebooks for **Real Options Analysis (ROA)**—valuing managerial flexibility in capital investments under uncertainty.

## Core Identity

$$\text{Expanded NPV} = \text{Static NPV} + \text{Real Option Value}$$

## Valuation Approaches Covered

1. **Binomial Lattice (`src/binomial.py`)** — Discrete-time risk-neutral tree supporting European and American (early-exercise) deferral, expansion, and abandonment options.
2. **Continuous-Time & PDE (`src/pde_bs.py`)** — Closed-form Black-Scholes benchmark and finite-difference PDE solver for early-exercise boundaries.
3. **Monte Carlo & Longstaff-Schwartz (`src/monte_carlo.py`)** — Path simulation with least-squares regression (LSM) for optimal early-exercise policies.
4. **Marketed Asset Disclaimer (`src/mad.py`)** — Treating the base-case PV of project cash flows as a twin asset to estimate volatility and run sensitivity matrices.

## Repository Structure

```text
real-options-lab/
├── README.md
├── requirements.txt
├── src/
│   ├── project.py        # Shared project parameters and static NPV
│   ├── binomial.py       # Binomial lattice valuation
│   ├── pde_bs.py         # Black-Scholes & PDE methods
│   ├── monte_carlo.py    # Monte Carlo & LSM simulation
│   └── mad.py            # MAD workflow & sensitivity analysis
├── notebooks/            # Interactive walkthroughs, plots, and comparisons
└── tests/                # Convergence and sanity checks
