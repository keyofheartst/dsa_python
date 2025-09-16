# # 3. Một mảng đã sắp xếp và sau đó bị xoay vòng (ví dụ: [4, 5, 6, 7, 0, 1, 2]).
# Tìm một target trong mảng này.
# kiểm tra xem mảng có phải là mảng xoay vòng hợp lệ không
# mảng xoay vòng sẽ là mảng mà được chia thành 2 đoạn sắp xếp,
# điểm xoay vòng là pivot
# Mục tiêu là phải tìm được điểm xoay vòng để biết sẽ duyệt theo chiều nào
# tìm ra điểm right hoặc left
a = [4, 5, 6, 7, 0, 1, 2]
x = 7
l = 0
r = 6
p= 0
while l <= r:
    m = l + (r-l) // 2
    if a[m] > a[m+1]:
        p = m
    else:
        r = m + 1

# 3. Tìm chỉ số của phần tử nhỏ nhất trong mảng mà lớn hơn hoặc bằng target
# #  Tìm chỉ số của phần tử lớn nhất trong mảng mà nhỏ hơn hoặc bằng target.
# # Nếu không có, trả về -1
# Nhỏ nhất trong mảng mà lớn hơn X
# ar = [1, 3, 5, 7, 9]
# min_tar = 6
# left = 0
# right = len(ar) -1
# result = -1
# while left <= right:
#     middle = left + (right - left) // 2
#     if ar[middle] > min_tar :
#         result = middle
#         right = middle -1
#     else:
#         left = middle + 1
#     
# print(result)

#Lớn nhất trong mảng mà nhỏ hơn X
ar = [1, 3, 5, 5, 7]
x = 6
l = 0
r = len(ar) -1
rs = -1
while l<= r:
    m = l + (r-l) // 2
    if ar[m] < x :
        rs = m
        l = m + 1
    else:
        r = m -1
print (rs)

# #Áp dụng cả Linear và Binary Search tìm vị trí số 5 trong [1, 3, 5, 7, 9].
# #1 Linear
# ar3 = [1, 3, 5, 7, 9]
# l2 = len(ar3)
# keyword = 10
# rs_linear = -1 # trong các bài tìm vị trí hãy cài đặt biến là số âm, vì bản thân mảng k tồn tại index âm
# # nếu để là 0,1... thì sẽ dễ nhầm lẫn với kết quả tìm thấy ở index 0,1..
# rs_bnr = -1 
# for i3 in range(l2):
#     if ar3[i3] == keyword:
#         rs_linear = i3
#         break
#     else:
#         rs_linear = -1
# print(f'Vị trí tìm theo linear là {rs_linear}')
# 
# left = 0
# right = l2-1 # là vị trí index không phải độ dài mảng , l2 = len, tức l2=5, còn index là 4
# while left <= right:
#     middle = (left + right) // 2
#     if ar3[middle] == keyword:
#         rs_bnr = middle  # Tìm thấy, gán vị trí và thoát vòng lặp
#         break
#     elif ar3[middle] < keyword:
#         # Nếu phần tử giữa nhỏ hơn từ khóa, tìm ở nửa bên phải
#         left = middle + 1
#     else: # ar3[middle] > keyword
#         # Nếu phần tử giữa lớn hơn từ khóa, tìm ở nửa bên trái
#         right = middle - 1
# print(f' Vị trí tìm theo binary là {rs_bnr}')
# 
# # các dạng khác của Binary Search
# # 1. Trong một mảng đã sắp xếp có các phần tử trùng lặp, tìm chỉ số của lần xuất hiện đầu tiên
# # và lần xuất hiện cuối của một giá trị nếu không tìm thấy trả về -1
# # 2. Tìm chỉ số của phần tử nhỏ nhất trong mảng mà lớn hơn hoặc bằng
# #  Tìm chỉ số của phần tử lớn nhất trong mảng mà nhỏ hơn hoặc bằng target.
# # Nếu không có, trả về -1
# # 3. Một mảng đã sắp xếp và sau đó bị xoay vòng (ví dụ: [4, 5, 6, 7, 0, 1, 2]).
# # Tìm một target trong mảng này.
# # 4. Tìm căn bậc hai của một số nguyên (tìm số nguyên lớn nhất X sao cho X*X <= N).
# # Tìm tốc độ tối thiểu để hoàn thành tất cả các nhiệm vụ trong một thời gian nhất định.

# arr = [1,2,2,3,4,5,5]
# fi = 3
# ls = 2
# left = 0
# right = len(arr) -1
# result = -1
# ar_rs = []
# while left <= right:
#     mid = left + (right - left) // 2
#     if arr[mid] == fi:
#         result = mid
#         right = mid -1 # thu hẹp không gian tìm kiếm theo yêu cầu tìm (đầu tiên/cuối cùng)
#     elif arr[mid] < fi:
#         left = mid + 1
#     else:
#         right = mid -1
# print(result)

# while left <= right:
#     middle = left + (right - left) // 2
#     if arr[middle] == ls:
#         result = middle
#         left = middle + 1
#     elif arr[middle] < ls:
#         left = middle + 1
#     else:
#         right = middle-1
# 
# print(result)

# Tìm phần tử đầu tiên và cuối trong một mảng tăng dần
# để tìm phần tử đầu tiên và cuối cùng trong 1 mảng tăng dần sử dụng tìm kiệm nhị phân
# vì kết quả có thể có 2 phần tử nên sẽ dùng mảng để lưu
# phạm vi tìm kiếm vẫn là từ left đến right với đk left <= right
# khoảng chia phạm vi tìm kiếm sẽ là middle = left + (right -left) //2
# kiểm tra nếu ar[middle] = fi thì lưu middle vào mảng
# Tiếp tục sử dụng tìm kiếm nhị phân với phần tử xuất hiện cuối cùng
# append vào mảng kết quả
# Như vậy mảng cuối cùng sẽ là kết quả, độ phức tạp thuật toán sẽ là 0(logn) + O(logn) = 2O(logn)


