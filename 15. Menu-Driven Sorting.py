
# 1. Bubble Sort
def bubble_sort(arr):
    n = len(arr)
    for i in range(n-1):
        for j in range(n-1-i):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr


# 2. Selection Sort
def selection_sort(arr):
    n = len(arr)
    for i in range(n-1):
        min_idx = i
        for j in range(i+1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


# 3. Insertion Sort
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i-1
        while j >= 0 and arr[j] > key:
            arr[j+1] = arr[j]
            j -= 1
        arr[j+1] = key
    return arr


# 4. Merge Sort
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr)//2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    result = []

    while left and right:
        if left[0] <= right[0]:
            result.append(left.pop(0))
        else:
            result.append(right.pop(0))

    return result + left + right


# 5. Quick Sort
def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[-1]
    smaller = [x for x in arr[:-1] if x <= pivot]
    bigger = [x for x in arr[:-1] if x > pivot]

    return quick_sort(smaller) + [pivot] + quick_sort(bigger)


# Main Menu
while True:
    print("\n===== SORTING MENU =====")
    print("1. Bubble Sort")
    print("2. Selection Sort")
    print("3. Insertion Sort")
    print("4. Merge Sort")
    print("5. Quick Sort")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        arr = list(map(int, input("Enter numbers: ").split()))
        print("Bubble Sort:", bubble_sort(arr))

    elif choice == 2:
        arr = list(map(int, input("Enter numbers: ").split()))
        print("Selection Sort:", selection_sort(arr))

    elif choice == 3:
        arr = list(map(int, input("Enter numbers: ").split()))
        print("Insertion Sort:", insertion_sort(arr))

    elif choice == 4:
        arr = list(map(int, input("Enter numbers: ").split()))
        print("Merge Sort:", merge_sort(arr))

    elif choice == 5:
        arr = list(map(int, input("Enter numbers: ").split()))
        print("Quick Sort:", quick_sort(arr))

    elif choice == 6:
        print("Program Exited Successfully!")
        break

    else:
        print("Invalid Choice! Please try again.")


     
