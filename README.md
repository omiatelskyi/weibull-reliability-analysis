# Weibull Reliability Analysis

Two-parameter Weibull analysis for equipment failure data: parameter
fitting by median-rank regression, reliability and failure probability
at any age, B-lives (B10, B50), and mean time to failure (MTTF).

Used in reliability engineering for rotating equipment, bearings,
and plant assets where failure times follow a Weibull distribution.

## Usage
```python
from weibull import fit_weibull, reliability, b_life
failures = [412, 685, 930, 1250, 1680, 2210, 2950, 3800]  # hours
fit = fit_weibull(failures)
print(fit.beta, fit.eta_hours)
print(reliability(1000, fit.beta, fit.eta_hours))
print(b_life(0.10, fit.beta, fit.eta_hours))  # B10 life
```

## Tests
```bash
python -m unittest discover -v
```

## Author
Oleksii Miatelskyi — Systems & Reliability Engineer, Port Alberni, BC, Canada.

## Extended analysis
- Hazard rate, conditional reliability after surviving to a given age
- Failure-mode reading from the shape parameter (infant mortality / random / wear-out)
- Expected failures for a fleet of units over a horizon
