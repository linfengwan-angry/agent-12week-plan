

def contains_duplicate(nums:list[int]) -> bool:
    if len(set(nums)) != len(nums):
        return True
    else:
        return False


if __name__ == "__main__":
    print(contains_duplicate([1, 2, 3, 1]))
    print(contains_duplicate([1, 2, 3, 4]))
