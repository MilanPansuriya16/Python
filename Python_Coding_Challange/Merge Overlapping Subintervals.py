'''
https://www.geeksforgeeks.org/problems/overlapping-intervals--170633/1
'''

'''
Problem:
    Given an array of intervals [start, end], merge all intervals that overlap
    and return the non-overlapping intervals that cover all the input ranges.

    Example:
        Input  : [[1,3], [2,4], [6,8], [9,10]]
        Output : [[1,4], [6,8], [9,10]]      ([1,3] and [2,4] overlap -> [1,4])

Approach (Sort + Linear Scan):
    1. Sort the intervals by their start value.
       After sorting, any interval that overlaps with the previous one
       must be right next to it, so we only need to compare neighbours.

    2. Create a result list and put the first interval in it.

    3. For every next interval [start, end], compare it with the LAST
       interval in the result list (call it last):
         - If start <= last[1]  -> they overlap.
               Merge them by extending the end:
               last[1] = max(last[1], end)
               (use max because the new interval may be fully inside the last one,
                e.g. [1,10] and [2,5] -> end must stay 10)
         - Else                 -> no overlap.
               Append the current interval to the result as a new interval.

    4. Return the result list.

Dry run:
    intervals = [[1,3], [2,4], [6,8], [9,10]]  (already sorted)
    result = [[1,3]]
    [2,4] : 2 <= 3 -> overlap -> result = [[1,4]]
    [6,8] : 6 >  4 -> no overlap -> result = [[1,4], [6,8]]
    [9,10]: 9 >  8 -> no overlap -> result = [[1,4], [6,8], [9,10]]

Complexity:
    Time  : O(n log n)  -> dominated by sorting, the scan itself is O(n)
    Space : O(n)        -> for the result list (O(1) extra if sorting in place)

Edge cases to think about:
    - Only one interval            -> return it as it is
    - Intervals touching [1,2],[2,3] -> merged into [1,3] (because start <= last end)
    - One interval inside another  -> end must be max(), not just the new end
    - Unsorted input               -> sorting in step 1 handles it
'''
#########################################################################################

class Solution:
    def mergeOverlap(self, arr):
        # Code here
        arr.sort()
        n = len(arr)
        result = []
        result.append(arr[0])

        for i in range(1, n):
            current_val = result[-1][1]
            next_val = arr[i][0]
            if current_val >= next_val:
                result[-1][1] = max(arr[i][1], result[-1][1])
            else:
                result.append(arr[i])

        return result

#########################################################################################