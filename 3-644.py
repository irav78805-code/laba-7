x = float(input("Введіть x: "))
y = float(input("Введіть y: "))

def check_point():    
    return ("YES", "NO")[not (-1 <= x <= 1 and -1 <= y <= 1)]


result = check_point()
print(f'Результат: {result}')
