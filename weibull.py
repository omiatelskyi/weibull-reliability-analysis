"""Two-parameter Weibull analysis by median-rank regression."""
from dataclasses import dataclass
import math

@dataclass
class WeibullFit:
    beta: float
    eta_hours: float
    r_squared: float
    n: int

def median_rank(i: int, n: int) -> float:
    return (i - 0.3) / (n + 0.4)

def fit_weibull(failure_times) -> WeibullFit:
    times = sorted(float(t) for t in failure_times)
    if len(times) < 3:
        raise ValueError("at least 3 failure times required")
    if any(t <= 0 for t in times):
        raise ValueError("times must be positive")
    xs, ys = [], []
    n = len(times)
    for i, t in enumerate(times, start=1):
        f = median_rank(i, n)
        xs.append(math.log(t)); ys.append(math.log(-math.log(1 - f)))
    mx, my = sum(xs)/n, sum(ys)/n
    sxy = sum((x-mx)*(y-my) for x, y in zip(xs, ys))
    sxx = sum((x-mx)**2 for x in xs); syy = sum((y-my)**2 for y in ys)
    beta = sxy / sxx
    eta = math.exp(mx - my / beta)
    r2 = (sxy**2) / (sxx * syy) if sxx and syy else 0.0
    return WeibullFit(round(beta, 4), round(eta, 2), round(r2, 4), n)

def reliability(t: float, beta: float, eta: float) -> float:
    return math.exp(-((t / eta) ** beta))

def failure_probability(t: float, beta: float, eta: float) -> float:
    return 1.0 - reliability(t, beta, eta)

def b_life(p: float, beta: float, eta: float) -> float:
    """Age by which fraction p of units fail."""
    if not 0 < p < 1: raise ValueError("p in (0,1)")
    return eta * ((-math.log(1 - p)) ** (1.0 / beta))

def mttf(beta: float, eta: float) -> float:
    return eta * math.gamma(1.0 + 1.0 / beta)
