'''
https://www.geeksforgeeks.org/problems/ceil-in-a-sorted-array/1
'''

'''
Binary search can be used to find the ceil in a sorted array efficiently.
'''
#########################################################################################

class Solution:
    def findCeil(self, arr, x):
        # code here
        
        n = len(arr)
        ceil = float('inf')
        i = 0
        j = n - 1
        
        if arr[-1] < x:
            return -1
            
        while i <= j:
            
            mid = (i + j)//2
            
            if arr[mid] < x:
                i = mid + 1
            else:
                ceil = min(ceil,mid)
                j = mid - 1
       
        return ceil
        
	
#########################################################################################