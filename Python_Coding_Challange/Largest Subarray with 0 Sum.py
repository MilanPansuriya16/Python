'''
https://www.geeksforgeeks.org/problems/largest-subarray-with-0-sum/1
'''

'''
For Problme Related to Largest Subarray with 0 Sum,K Sum, etc.
Use below Method.
Prefix Sum 
Hash Map to store prefix sums and their first occurrence index
Time Complexity: O(n)
Space Complexity: O(n)
'''
#########################################################################################

class Solution:
    def maxLength(self, arr):
        # code here
        
        prefix_sum = 0
        hash_map = {}
        n = len(arr)
        max_len = 0
        
        for i in range(n):
            prefix_sum = prefix_sum + arr[i]
            
            # If sum from index 0 to i is 0
            if prefix_sum == 0:
                max_len = i + 1
            
            # If prefix sum seen before    
            elif prefix_sum in hash_map:
                max_len = max(max_len,i - hash_map[prefix_sum])
                
            # Store first occurrence only    
            else:
                hash_map[prefix_sum] = i
                
                
        return max_len
	
#########################################################################################