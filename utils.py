from decimal import Decimal

def calculate_balance_denominations(amount):
    denom_values = [500, 50, 20, 10, 5, 2, 1]
    result = {}
    remaining = int(amount)

    for denom in denom_values:
        count = remaining // denom
        if count > 0:
            result[denom] = count
            remaining %= denom

    return result
