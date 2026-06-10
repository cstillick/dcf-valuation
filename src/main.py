from .dcf import value
def main():
    res = value(base_fcf=500e6,
                growth_rates=[0.12, 0.10, 0.08, 0.06, 0.05],
                wacc=0.09, terminal_growth=0.025,
                net_debt=1.2e9, shares=200e6)
    print(f"Enterprise value: ${res['enterprise_value']/1e9:.2f}B")
    print(f"Equity value:     ${res['equity_value']/1e9:.2f}B")
    print(f"Implied share price: ${res['share_price']:.2f}")
if __name__ == "__main__":
    main()
