import math

def sum_sin_powers(n: int, x: float) -> float:
    sin_x = math.sin(x)
    total = 0.0
    current_power = sin_x
    
    for _ in range(1, n + 1):
        total += current_power
        current_power *= sin_x
    
    return total


n = int(input("Введите натуральное n: "))
x = float(input("Введите действительное x: "))

result = sum_sin_powers(n, x)
print(f"sin({x}) + sin²({x}) + ... + sin^{n}({x}) = {result}")