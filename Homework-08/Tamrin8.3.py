def calculate_net_income(total_income: float, deduction: float) -> float:
    """This function calculates net income.
    :param total_income: total income of person
    :param deduction: deductions
    :return: net income
    """
    return total_income - deduction

def calculate_tax(net_income: float) -> float:
    """This function calculates tax based on net income.
    :param net_income: net income of person
    :return: tax amount
    """
    tax = 0.2 * net_income
    return tax

def process_tax(total_income: float, deduction: float) -> float:
    """This function calculates total tax using modular functions.
    :param total_income: total income
    :param deduction: deductions
    :return: tax amount
    """
    net_inc = calculate_net_income(total_income, deduction)
    tax_amount = calculate_tax(net_inc)
    return tax_amount

my_tax = process_tax(total_income=10000000, deduction=2000000)
print(f"Calculated Tax: {my_tax}")