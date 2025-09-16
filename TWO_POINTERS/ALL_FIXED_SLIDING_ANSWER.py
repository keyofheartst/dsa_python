# Tìm đoạn con có độ dài K có tổng các phần tử lớn nhất trong một dãy số. 
# Ví dụ, với dãy số [1, 4, 2, 10, 2, 3, 1, 0, 20] và K=3, kết quả sẽ là 10 + 2 + 3 = 15.
# Tổng lớn nhất hoặc nhỏ nhất của đoạn con có độ dài <= K:
def max_sum_sub_arr(arr_input:list, k:int) -> int:
    n = len(arr_input)
    if n<k:
        return -1
    max_sum = current_sum = sum(arr_input[:k])
    for right in range(k,n):
        current_sum = current_sum + arr_input[right] - arr_input[right-k]
        max_sum = max(max_sum, current_sum)
    return max_sum

# arr = [1, 4, 2, 10, 2, 3, 1, 0, 20]
# print(max_sum_sub_arr(arr,3))

def min_sum_sub_arr(arr_input:list, k:int) -> int:
    n = len(arr_input)
    if n<k:
        return -1
    # min_sum = float('inf') chỉ khởi tạo cách này nếu min_sum chưa được tính
    # hoặc chưa có logic tính
    min_sum = current_sum = sum(arr_input[:k])
    for i in range(k,n):
        current_sum = current_sum + arr_input[i] - arr_input[i-k]
        min_sum = min(min_sum, current_sum)
        
    return min_sum

arr = [1, 4, 2, 10, 2, 3, 1, 0, 20]
print(min_sum_sub_arr(arr,4))


