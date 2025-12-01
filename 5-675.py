nums = list(map(int, input("Введіть числа: ").split()))

def is_arithmetic_progression(nums):
    if len(nums) < 2:
        return True
    
    d = nums[1] - nums[0]  
    res = []
    for i in range(1, len(nums)):
        res.append(nums[i] - nums[i - 1] == d)
    return all(res)

# Виклик функції
result = is_arithmetic_progression(nums)
print(result)
