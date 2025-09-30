def add(a: float, b: float) -> float:
    """加算を行う"""
    return a + b


def subtract(a: float, b: float) -> float:
    """減算を行う"""
    return a - b


def multiply(a: float, b: float) -> float:
    """乗算を行う"""
    return a * b


def divide(a: float, b: float) -> float:
    """除算を行う"""
    if b == 0:
        raise ValueError("0で除算することはできません")
    return a / b


def main():
    """四則演算のデモ"""
    a = 10
    b = 5

    print(f"{a} + {b} = {add(a, b)}")
    print(f"{a} - {b} = {subtract(a, b)}")
    print(f"{a} * {b} = {multiply(a, b)}")
    print(f"{a} / {b} = {divide(a, b)}")


if __name__ == "__main__":
    main()
