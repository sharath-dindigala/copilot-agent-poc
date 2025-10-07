def sum_list(nums):
    total = 0
    for n in nums:
        total += n  # Fix: accumulate sum
    return total

if __name__ == "__main__":
    print(sum_list([1,2,3]))  # expected 6
