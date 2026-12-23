'''
https://www.geeksforgeeks.org/problems/peak-element/1
'''

'''
Binary search can be used to find a peak element in the array.
A peak element is an element that is greater than its neighbors.
The idea is to compare the middle element with its next element.
If the middle element is smaller than the next element, then the peak lies on the right side.
Otherwise, the peak lies on the left side (including the middle element).
'''
#########################################################################################

class Solution:   
    def peakElement(self, arr):
        # code here
        
        n = len(arr)
        i = 0
        j = n - 1
        
        
        while i < j:
            mid = (i+j)//2
            
            if arr[mid] < arr[mid+1]:
                i = mid + 1
            else:
                j = mid
            
        
        return i
        
#########################################################################################