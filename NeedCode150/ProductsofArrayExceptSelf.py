class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        l = len(nums)
        pre, post, r = [1]*l, [1]*l, [1]*l
        for p in range(1, l):
            pre[p] = pre[p-1] * nums[p-1]

        for po in range(l-2, -1, -1):
            post[po] = post[po+1] * nums[po+1]

        for n in range(l):
            r[n] = pre[n]*post[n]
        return r

        '''
        ----------Best Answer----------
            res = [1] * (len(nums))

            prefix = 1
            for i in range(len(nums)):
                res[i] = prefix
                prefix *= nums[i]
            postfix = 1
            for i in range(len(nums) - 1, -1, -1):
                res[i] *= postfix
                postfix *= nums[i]
            return res
        '''

        # r = []
        # for n in range(len(nums)):
        #     pre, post = 1, 1
        #     for p in nums[:n]:
        #         pre *= p
        #     for po in nums[(n+1):]:
        #         post *= po
        #     # pre_post[n] = [pre, post]
        #     # print(n, pre, post)
        #     r.append(pre*post)
        # return r

        # pre_post = []
        # r = []
        # for n in range(len(nums)):
        #     if n == 0:
        #         pre, post = 1, 1
        #         for p in nums[:n]:
        #             pre *= p
        #         for po in nums[(n+1):]:
        #             post *= po
        #         pre_post.append([pre, post])
        #     else:
        #         pre = pre_post[n-1][0]*nums[n-1]
        #         post = pre_post[n-1][1]//(nums[n] or 1)

        #         pre_post.append([pre, post])

        #     print(n, pre, post)
        #     r.append(pre_post[n][0]*pre_post[n][1])
        # return r

        # r = []
        # for n in range(len(nums)):
        #     v = 1
        #     nA = nums[:]
        #     # del nA[n]
        #     nA[n] = 1
        #     for p in nA:
        #         v *= p
        #     r.append(v)
        # return r


'''

Products of Array Except Self
Medium
Given an integer array nums, return an array output where output[i] is the product of all the elements of nums except nums[i].

Each product is guaranteed to fit in a 32-bit integer.

Follow-up: Could you solve it in 
O
(
n
)
O(n) time without using the division operation?

Example 1:

Input: nums = [1,2,4,6]

Output: [48,24,12,8]
Example 2:

Input: nums = [-1,0,1,2,3]

Output: [0,-6,0,0,0]
Constraints:

2 <= nums.length <= 100,000
-30 <= nums[i] <= 30
The product of any prefix or suffix of nums is guaranteed to fit in a 32-bit integer.


'''
