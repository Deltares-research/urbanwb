from tabulate import tabulate


def display_balance_table(title, headers, values):
    print("\n")
    print(title)
    print(tabulate([values], headers, tablefmt="presto"))
