import pytest
from src.dcf import project_fcf, terminal_value, enterprise_value, value

def test_projection():
    f = project_fcf(100, [0.1, 0.1])
    assert abs(f[0] - 110) < 1e-9 and abs(f[1] - 121) < 1e-9

def test_terminal_requires_wacc_gt_growth():
    with pytest.raises(ValueError):
        terminal_value(100, 0.10, 0.08)

def test_higher_wacc_lowers_value():
    g = [0.05]*5
    v1 = enterprise_value(project_fcf(100, g), 0.08, 0.02)
    v2 = enterprise_value(project_fcf(100, g), 0.12, 0.02)
    assert v2 < v1

def test_full_valuation_keys():
    r = value(100, [0.05]*5, 0.09, 0.02, net_debt=50, shares=10)
    assert r["share_price"] == r["equity_value"] / 10
