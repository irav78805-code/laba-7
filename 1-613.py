def biggest_of_three():
    a, b, c = map(int, input("Введіть числа: ").split())
    return max(a, b, c)

biggest_num = biggest_of_three()
print(f' Найбільше число: {biggest_num}')
