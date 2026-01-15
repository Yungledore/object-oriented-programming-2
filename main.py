class expression:
    def __init__(self, n1, n2, n3):
        self.num1 = n1
        self.num2 = n2
        self.num3 = n3

    def calculate_addition(self):
        total = self.num1 + self.num2 + self.num3
        print(f"The sum of the numbers is: {total}")


expression1 = expression(10, 20, 30)
expression1.calculate_addition()

expression2 = expression(5, 15, 25)
expression2.calculate_addition()