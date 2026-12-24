'''
https://www.geeksforgeeks.org/problems/smallest-divisor/1
'''

'''
Binary search can be used to find the smallest divisor that satisfies the condition.
Need to find the range of possible divisors, which is from 1 to the maximum number in the array.
then solve using binary search to find the smallest divisor that allows the sum of the division results to be less than or equal to k.
'''
#########################################################################################

class Solution:
    def smallestDivisor(self, arr, k):
        # Code here
        
        i = 1
        j = max(arr)
        result = float('inf')
        
        while i <= j:
            mid = (i+j)//2
            
            total = 0
            for val in arr:
                total += (val+mid-1)//mid
                
            
            if total <= k:
                result = min(result,mid)
                j = mid - 1
            else:
                i = mid + 1
            
        return result
        
#########################################################################################