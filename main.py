class Calculator:
    """A small calculator used to exercise documentation generation."""

    def __init__(self):
        self.history = []

    def add(self, a, b):
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result

    def subtract(self, a, b):
        result = a - b
        self.history.append(f"{a} - {b} = {result}")
        return result

    def get_history(self):
        return self.history


def main():
    calc = Calculator()
    calc.add(2, 3)
    calc.subtract(10, 4)
    for entry in calc.get_history():
        print(entry)


if __name__ == "__main__":
    main()
