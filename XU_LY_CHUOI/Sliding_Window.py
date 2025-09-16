# sliding window là thuật toán dùng để tìm kiếm 1 đoạn con của chuỗi / mảng
# thỏa mãn một điều kiện nào đó, bằng cách trượt các "nhóm" theo điều kiện
# sau mỗi lần trượt thì loại bỏ đoạn left đã được tính(tăng left lên) cho đến khi kết thúc
# 1.  Tìm tổng lớn nhất của một đoạn con có độ dài k trong mảng arr.
# - Bước 1 kiểm tra k với len của mảng hoặc chuỗi nếu k lớn hơn thì return
# - Bước 2: Tính tổng từ đầu mảng đến k để tránh phải duyệt mảng từ 0 -> k
#	Tổng_max = tổng_hiện_tại = tổng(0:k)    
# - Bước 3: Tính tổng từ k đến len(arr)-1 với công thức sliding window
# Công thức tính sẽ là tổng_hiện_tại = tổng_hiện_tại + a[i] - a[i-k]
# tại sao công thức lại là như thế này, đây là mấu chốt của thuật toán sliding window
# ví dụ mảng [2, 1, 5, 1, 3, 2] với k = 3 ,
# lần 1 tổng từ 0 đến 3 là 8
# lần tiếp theo ta nhận thấy mỗi nhóm cần tính tổng sẽ giữ có dạng
# left,..,right chỉ có left và right thay đổi còn bên trong giữ nguyên
# nên tổng mới sẽ có dạng = tổng_hiện_tại + right - left
# điều cần làm là xác định giá trị của left và right
# để tính left và right ta nhận thấy như sau :
# vòng lặp chạy từ k đến len(a)-1 tức i = 3, mỗi lần tăng 1 đơn vị
# phần tử cần loại là a[0] = i tại i =k (3-3) và chính i
# như vậy công thức chung sẽ là tổng_hiện_tại = tổng_hiện_tại + a[i] -a[i-k]
# - Bước 4 : so sánh tổng hiện tại với tổng max, cái nào lớn hơn thì lấy

def sliding_window_sum(arr, k) -> int:
    if k > len(arr):
         return -1
        
    sum_max = sum_current = sum(arr[:k])
    for i in range(k, len(arr)-1):
        sum_current += arr[i] - arr[i-k]
        
    sum_max = max(sum_max, sum_current)
    return sum_max
arr_input = [2, 1, 5, 1, 3, 2]
print("Tổng lớn nhất của đoạn con có độ dài k là :")
print(sliding_window_sum(arr_input,3))

#Tìm chuỗi con dài nhất không có ký tự lặp lại: s = "abcabcbb" → "abc" (length 3).
def lenght_of_longest_substring(s):
    lenght = 0
    max_lenght = 0
    d_rs = {} # Lưu lại vị trí cuối cùng của mỗi ký tự đã duyệt
    for right in range(len(s)):
        if s[right] in d_rs:
            left = max(left, d_rs[s[right]] + 1]
        d_rs[s[right]] = right
        max_lengt = max(max_lenght,right - left + 1)
    return max_lenght
    