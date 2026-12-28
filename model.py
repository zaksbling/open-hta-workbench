from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class Outcome:
    cost: float
    qalys: float


def run_model(progression: float, annual_price: float, *, years: int = 10, discount: float = 0.035) -> Outcome:
    """Annual-cycle cohort model with start-of-cycle costs and utilities."""
    if not isfinite(progression) or not 0 <= progression <= 0.97:
        raise ValueError("Progression must be between 0 and 0.97.")
    if not isfinite(annual_price) or annual_price < 0:
        raise ValueError("Annual price must be finite and non-negative.")
    if years < 1:
        raise ValueError("The time horizon must be at least one year.")
    if not isfinite(discount) or discount < 0:
        raise ValueError("The discount rate must be finite and non-negative.")
    stable, progressed, dead = 1.0, 0.0, 0.0
    cost = qalys = 0.0
    for cycle in range(years):
        weight = (1 + discount) ** -cycle
        cost += weight * (stable * (1_500 + annual_price) + progressed * 5_000)
        qalys += weight * (stable * 0.80 + progressed * 0.50)
        stable, progressed, dead = (
            stable * (1 - progression - 0.03),
            stable * progression + progressed * 0.80,
            dead + stable * 0.03 + progressed * 0.20,
        )
    return Outcome(cost=cost, qalys=qalys)


def compare(treatment: Outcome, comparator: Outcome, threshold: float) -> dict:
    delta_cost = treatment.cost - comparator.cost
    delta_qalys = treatment.qalys - comparator.qalys
    return {
        "incremental_cost": delta_cost,
        "incremental_qalys": delta_qalys,
        "icer": delta_cost / delta_qalys if delta_cost > 0 and delta_qalys > 0 else None,
        "incremental_net_monetary_benefit": threshold * delta_qalys - delta_cost,
    }
