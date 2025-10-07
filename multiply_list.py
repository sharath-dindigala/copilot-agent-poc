def multiply_list(nums):
    product = 1
    for n in nums:
        product *= n
    return product

if __name__ == "__main__":
    print(multiply_list([1,2,3]))  # expected 6
