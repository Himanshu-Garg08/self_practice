def bubble_sort(a):
    n = len(a)
    for i in range(n):
        swapped = False
        for j in range(n-i-1):
            if a[j] > a[j+1]:
                a[j],a[j+1] = a[j+1],a[j]
                swapped = True
        if not swapped:
            break

    return a

def selection_sort(a):
    n = len(a)
    for i in range(n):
        min_idx = i
        for j in range(i,n):
            if a[min_idx] > a[j]:
                min_idx = j
        a[min_idx] , a[i] = a[i], a[min_idx]
    return a

def merge_sort(a):
    if len(a) <= 1:
        return a
    n = len(a)
    mid = n//2
    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])

    final = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
           final.append(left[i]) 
           i += 1
            
        elif left[i] > right[j]:
            final.append(right[j])
            j += 1
            

    final.extend(left[i:])
    final.extend(right[j:])
    return final


if __name__ == "__main__":
    print(merge_sort([1,3,7,-5]))
    print(bubble_sort([1,3,7,-5]))
    print(selection_sort([1,3,7,-5]))


    print(merge_sort([9, 4, 7, 3, 8, 2, 1]))
    print(bubble_sort([9, 4, 7, 3, 8, 2, 1]))
    print(selection_sort([9, 4, 7, 3, 8, 2, 1]))

    print(merge_sort([]))
    print(bubble_sort([]))
    print(selection_sort([]))

    print(merge_sort([5]))
    print(bubble_sort([5]))
    print(selection_sort([5]))

    print(merge_sort([4, 2, 4, 1, 2]))
    print(bubble_sort([4, 2, 4, 1, 2]))
    print(selection_sort([4, 2, 4, 1, 2]))

    print(merge_sort([1, 2, 3, 4, 5]))
    print(bubble_sort([1, 2, 3, 4, 5]))
    print(selection_sort([1, 2, 3, 4, 5]))
else:
    pass