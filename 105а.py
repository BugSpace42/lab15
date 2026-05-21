def expression_a(n: int, x: float) -> float:
    return (x ** (n ** 2)) / (2 ** n)


n = int(input("Введите натуральное n: "))
x = float(input("Введите действительное x: "))

result = expression_a(n, x)
print(f"x^(n²) / 2^n = {result}")