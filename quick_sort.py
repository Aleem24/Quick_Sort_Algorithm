def quick_sort(nums):
    if len(nums) <= 1:
        return nums

    pivot = nums[0]
    left = [x for x in nums[1:] if x < pivot]
    right = [x for x in nums[1:] if x >= pivot]
    return quick_sort(left) + [pivot] + quick_sort(right)

arr = [1, 10, 5, 7, 8, 6, 3, 4, 9, 2]
print(f"Main Array = {arr}")
print(f"Sorted Array = {quick_sort(arr)}")
