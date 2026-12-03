'''
https://www.geeksforgeeks.org/problems/merge-two-sorted-arrays-1587115620/1
'''

'''
Problem:
    Given two sorted arrays a[] and b[], merge them WITHOUT using extra space so that
    the smallest len(a) elements end up in a[] and the remaining (largest) elements
    end up in b[]. Both arrays must be sorted at the end.

    Example:
        a = [1, 5, 9, 10, 15, 20]
        b = [2, 3, 8, 13]
        Output: a = [1, 2, 3, 5, 8, 9], b = [10, 13, 15, 20]

Approach (Swap + Sort):
    Key idea: a[] must hold the smallest elements, b[] the largest ones.
    So any big element in a[] and any small element in b[] are in the wrong place.

    1. Put one pointer i at the END of a[] (the largest element of a)
       and another pointer j at the START of b[] (the smallest element of b).

    2. Compare a[i] and b[j]:
         - If a[i] < b[j]  -> everything left in a[] is smaller than everything
                              left in b[], so all elements are already on the
                              correct side. Stop moving, nothing more to fix.
         - Else (a[i] >= b[j]) -> a[i] is too big for a[] and b[j] is too small
                              for b[], so swap them, then move i left (i -= 1)
                              and j right (j += 1).

    3. Repeat until i < 0 or j reaches the end of b[].
       Now a[] contains the smallest elements and b[] the largest,
       but each array may be out of order because of the swaps.

    4. Sort a[] and sort b[] again to restore the sorted order.

Dry run:
    a = [1, 5, 9, 10, 15, 20], b = [2, 3, 8, 13]
    i=5 (20), j=0 (2)  -> 20 >= 2  -> swap -> a=[1,5,9,10,15,2],  b=[20,3,8,13]
    i=4 (15), j=1 (3)  -> 15 >= 3  -> swap -> a=[1,5,9,10,3,2],   b=[20,15,8,13]
    i=3 (10), j=2 (8)  -> 10 >= 8  -> swap -> a=[1,5,9,8,3,2],    b=[20,15,10,13]
    i=2 (9),  j=3 (13) -> 9  <  13 -> stop
    sort a -> [1, 2, 3, 5, 8, 9]
    sort b -> [10, 13, 15, 20]

Complexity:
    Time  : O(min(n, m) + n log n + m log m)  -> swap loop + the two final sorts
    Space : O(1)                              -> only swaps inside the given arrays

Other ways to solve it (good to know):
    - Gap method (Shell sort idea): start with gap = ceil((n+m)/2), compare elements
      that are 'gap' apart across both arrays and swap if out of order, then
      shrink the gap (gap = ceil(gap/2)) until gap becomes 1.
      Time O((n+m) log(n+m)), Space O(1), and needs no sorting at the end.
    - Brute force: copy both into a new array, sort, and copy back
      -> simple but uses O(n+m) extra space, which the problem does not allow.
'''

#########################################################################################

class Solution:
    def mergeArrays(self, a, b):
        # code here
        
        
        i = len(a) - 1
        j = 0
        
        while i >= 0 and j < len(b):
            if a[i] < b[j]:
                i -= 1
            else:
                a[i],b[j] = b[j],a[i]
                i -= 1
                j += 1
        
        a.sort()
        b.sort()
        
        return 0
	
#########################################################################################