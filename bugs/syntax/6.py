def evaluate(expression):
    print("\t\tCalculator\n\n")
    user_input = input("expression or exit: ")
    while user_input != "exit":
        try:
            print("The result is {0}".format(evaluate(user_input)))
        except Exception:
            print("invalid syntax!")
            user_input = input("expression or exit: ")
    print("program end")
