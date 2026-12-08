'''
https://www.geeksforgeeks.org/problems/floor-in-a-sorted-array-1587115620/1
'''

'''
Binary search can be used to find the floor in a sorted array efficiently.
'''
#########################################################################################

class Solution:
    def findFloor(self, arr, x):
        # code here
        
        n = len(arr)
        floor = -1
        i = 0
        j = n-1
        
        
        while i <= j:
            
            mid = (i + j)//2
            
            if arr[mid] > x:
                j = mid - 1
            else:
                floor = max(floor,mid)
                i = mid + 1
        
        return floor
        
	
#########################################################################################