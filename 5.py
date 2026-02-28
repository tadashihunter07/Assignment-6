def remove_odds(nums):
    return [x for x in nums if x % 2 == 0]

# Test main:
original = [1, 2, 3, 4, 5, 6, 7, 8]
cut_down = remove_odds(original)

print("Original:", original)
print("No odds :", cut_down)