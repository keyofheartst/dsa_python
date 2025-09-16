#  [8, 7, 2, 1, 0, 9, 6]
def partitionArr(arr, low, high):
    # chọn phần tử cuối cùng làm pivot
    pv = arr[high]
    # i là biến con trỏ cho phần tử lớn hơn
    i = low - 1
    # thực hiện duyệt toàn bộ mảng so sánh với pivot để chia mảng
    # thành 2 phần Nhỏ hơn pivot bên Trái, Lớn hơn pivot bên Phải
    for j in range(low, high):
        if arr[j] <= pv:
            # mỗi lần so sánh phần tử đang xét với phần tử pivot
            # nếu phần tử đang xét mà nhỏ hơn thì giữ nguyên và dịch con trỏ lên 1 bậc
            i = i + 1
            (arr[i], arr[j]) = (arr[j], arr[i])
    (arr[i+1], arr[high]) = (arr[high],arr[i+1])
    return i + 1
    
def quickSort(arr, low, high):
    if low < high:
        pi = partitionArr(arr, low, high)
        quickSort(arr, low, pi-1)
        quickSort(arr, pi+1,high)
        
arr_input =  [8, 7, 2, 1, 0, 9, 6]
quickSort(arr_input, 0, len(arr_input) -1)
print(arr_input)
            
    
# Quick Sort không Đệ Quy
