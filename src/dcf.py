"""Discounted cash flow company valuation: project free cash flows, discount at
WACC, add a Gordon-growth terminal value, and back out per-share value."""

def project_fcf(base_fcf, growth_rates):
    """growth_rates: list of annual growth rates, one per forecast year."""
    fcfs = []; fcf = base_fcf
    for g in growth_rates:
        fcf = fcf * (1 + g); fcfs.append(fcf)
    return fcfs

def terminal_value(last_fcf, terminal_growth, wacc):
    if wacc <= terminal_growth:
        raise ValueError("WACC must exceed terminal growth")
    return last_fcf * (1 + terminal_growth) / (wacc - terminal_growth)

def enterprise_value(fcfs, wacc, terminal_growth):
    pv = 0.0
    for t, fcf in enumerate(fcfs, start=1):
        pv += fcf / (1 + wacc) ** t
    tv = terminal_value(fcfs[-1], terminal_growth, wacc)
    pv += tv / (1 + wacc) ** len(fcfs)
    return pv

def equity_value(ev, net_debt):
    return ev - net_debt

def share_price(equity_val, shares_outstanding):
    return equity_val / shares_outstanding

def value(base_fcf, growth_rates, wacc, terminal_growth, net_debt, shares):
    fcfs = project_fcf(base_fcf, growth_rates)
    ev = enterprise_value(fcfs, wacc, terminal_growth)
    eq = equity_value(ev, net_debt)
    return {"fcfs": fcfs, "enterprise_value": ev, "equity_value": eq,
            "share_price": share_price(eq, shares)}
