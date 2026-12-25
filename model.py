def equity_value(revenue, multiple, debt, cash):
    if revenue <= 0 or min(multiple,debt,cash) < 0:
        raise ValueError("Invalid inputs")
    return revenue*multiple-debt+cash

def scenarios():
    return [equity_value(100,m,30,10) for m in [2,3,4,5,6]]

if __name__ == "__main__":
    print(scenarios())
