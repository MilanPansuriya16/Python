nums = [1,2,5,9]
threshold = 5


i = 1
j = threshold
result = float('inf')
while i <= j:
    mid = (i+j)//2
    total = 0
    for val in nums:
        total = total + (val + mid - 1//mid)

    if total <= threshold:
        result = min(result,total)
        j = mid - 1
    else:
        i = mid + 1
print(result)
