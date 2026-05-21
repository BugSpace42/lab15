def expression_b(n: int, x: float) -> float:
    return (x ** (n ** 3)) / (3 ** n)

n = int(input("Введите натуральное n: "))
x = float(input("Введите действительное x: "))

result = expression_b(n, x)
print(f"x^(n³) / 3^n = {result}")