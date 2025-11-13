"""
Calculate result of expression
expression String: The expression
type Type (optional): Number type [int, float]

Changed the user input tabulation

pr: https://github.com/keon/algorithms/pull/463
"""
def evaluate(expression):
    print("\tCalculator\n")
    user_input = input("expression or exit: ")
    while user_input != "exit":
        try:
            print("The result is {0}".format(evaluate(user_input)))
        except Exception:
            print("invalid syntax!")
        user_input = input("expression or exit: ")
    print("program end")
