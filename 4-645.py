x = float(input("Введіть x: "))
y = float(input("Введіть y: "))

def check_rhombus():
    return ("YES", "NO")[not (abs(x) + abs(y) <= 1)]


result = check_rhombus()
print(f'Результат: {result}')
