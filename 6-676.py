nums = list(map(float, input("Введіть числа: ").split()))

def is_geometric_progression():
    if len(nums) < 2:
        return True
    
    if nums[0] == 0:
        return all(x == 0 for x in nums)
    
    r = nums[1] / nums[0]
    
    return all(nums[i-1] * r == nums[i] for i in range(1, len(nums)))

print(is_geometric_progression())
