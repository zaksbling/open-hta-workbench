import pytest

from model import compare, run_model


def test_one_cycle_matches_hand_calculation():
    result = run_model(0.12, 3_000, years=1)
    assert result.cost == pytest.approx(4_500)
    assert result.qalys == pytest.approx(0.80)


def test_identical_arms_have_zero_incremental_outcomes():
    arm = run_model(0.22, 0)
    result = compare(arm, arm, 25_000)
    assert result["incremental_cost"] == pytest.approx(0)
    assert result["incremental_qalys"] == pytest.approx(0)
    assert result["icer"] is None


def test_lower_price_improves_net_benefit_without_changing_qalys():
    comparator = run_model(0.22, 0)
    base = compare(run_model(0.12, 3_000), comparator, 25_000)
    scenario = compare(run_model(0.12, 2_500), comparator, 25_000)
    assert scenario["incremental_qalys"] == pytest.approx(base["incremental_qalys"])
    assert scenario["incremental_cost"] < base["incremental_cost"]
    assert scenario["incremental_net_monetary_benefit"] > base["incremental_net_monetary_benefit"]


def test_rejects_progression_that_exceeds_available_probability():
    with pytest.raises(ValueError):
        run_model(0.98, 3_000)
