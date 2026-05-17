n = int(input("Enter total number of elements in an array: "))
arr = []

for i in range(n):
    num = int(input("Enter array element number: "))
    arr.append(num)

def selection(n, arr):

    for i in range(n):
        min = i

        for j in range(i + 1, n):
            if arr[j] < arr[min]:
                min = j
        
        arr[i], arr[min] = arr[min], arr[i]

selection(n, arr)
print("Sorted Array:", arr)