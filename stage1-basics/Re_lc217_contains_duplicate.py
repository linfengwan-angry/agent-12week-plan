def contains_duplicate(nums:list[int]) -> bool:
    if len(set(nums)) != len(nums):
        return True

    else:
        return False

if __name__ == "__main__":
    print(contains_duplicate([7, 8, 9, 7]))
    print(contains_duplicate([10, 20, 30]))