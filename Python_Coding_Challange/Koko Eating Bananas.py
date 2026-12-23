'''
https://www.geeksforgeeks.org/problems/koko-eating-bananas/1
'''

'''
Binary search can be used to find the minimum eating speed Koko needs to finish all bananas within H hours.
Need to find the range of possible eating speeds, which is from 1 to the maximum number of bananas in any pile.
then solve using binary search to find the minimum eating speed that allows Koko to finish all bananas within H hours.
'''
#########################################################################################

class Solution:
    def kokoEat(self, arr, k):
        # Code here
        
        i = 1
        j = max(arr)
        
        while i <= j:
            mid = (i+j)//2
            
            total_hours = 0
            for banana in arr:
                total_hours += (banana+mid-1)//mid
            
            
            if total_hours <= k:
                j = mid - 1
            else:
                i = mid + 1
        
        return i
        
#########################################################################################