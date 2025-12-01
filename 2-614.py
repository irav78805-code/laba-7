a, b, c = map(int, input("Введіть числа: ").split())

def is_triangle():
    print(f"ЧИ існує трикутник: {a + b > c and a + c > b and b + c > a}  ")

is_triangle()