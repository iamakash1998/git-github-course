"""Simple testing script."""

def greet(name: str) -> str:
    return f"Hello, {name}! Welcome to Python testing."


def add(a: float, b: float) -> float:
    return a + b


if __name__ == "__main__":
    print(greet("Akash"))
    print("2 + 3 =", add(2, 3))
