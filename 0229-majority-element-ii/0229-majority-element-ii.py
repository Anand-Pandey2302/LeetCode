class Solution(object):
    def majorityElement(self, nums):
        count1 = count2 = 0
        candidate1 = candidate2 = None

        for num in nums:
            if num == candidate1:
                count1 += 1
            elif num == candidate2:
                count2 += 1
            elif count1 == 0:
                candidate1 = num
                count1 = 1
            elif count2 == 0:
                candidate2 = num
                count2 = 1
            else:
                count1 -= 1
                count2 -= 1

        result = []
        n = len(nums)

        for candidate in (candidate1, candidate2):
            if candidate is not None and nums.count(candidate) > n // 3:
                if candidate not in result:
                    result.append(candidate)

        return result