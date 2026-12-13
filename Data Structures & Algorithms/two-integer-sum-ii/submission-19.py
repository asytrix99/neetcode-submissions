class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # l, r pointer, move l if sum < target, move r if sum > target
        l, r = 0, len(numbers) - 1
        while l < r:
            # consider duplicated numbers in between
            if numbers[l] + numbers[r] < target or (l != 0 and numbers[l] == numbers[l - 1]):
                l += 1
            elif numbers[l] + numbers[r] > target or (r != len(numbers) - 1 and numbers[r] == numbers[r + 1]):
                r -= 1
            else:
                return [l + 1, r + 1]
        return []
