def sum_list(nums):
    total = 0
    for n in nums:
        total = n   # BUG: should add, not assign
    return total

if __name__ == "__main__":
    print(sum_list([1,2,3]))  # expected 6
