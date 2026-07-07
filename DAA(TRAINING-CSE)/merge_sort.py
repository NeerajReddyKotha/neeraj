def merge_sort(arr):
    if len(arr)<=1:
        return arr
    mid = len(arr)//2 
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left,right)
def merge(l,r):
 result =[]
 if l[0] < r[0]:
    result.append(l.pop(0))
 else: 
    result.append(r.pop(0))
            
 return result + l + r

arr = [7,3,9,1,10]
print(merge_sort(arr))
