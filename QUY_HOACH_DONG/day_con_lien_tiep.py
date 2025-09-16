# Bài tập 1: Tìm tổng lớn nhất của dãy con liên tiếp (Largest Contiguous Subarray Sum)
# Viết hàm Python nhận vào một danh sách số nguyên,
# trả về tổng lớn nhất của một dãy con liên tiếp.
# Nếu tất cả phần tử âm, trả về 0.
# Ví dụ: input = [-1, -3, 5, -4, 3, -6, 9, 2] → output = 11 (dãy con )

# Cách 1 : Tìm dãy con tăng liên tiếp có độ dài lớn nhất với 2 vòng lặp
# Độ dài Dãy Con Tăng Dài Nhất" (LIS)
input_arr = [-1, -3, 5, -4, 3, -6, 9, 2]  

n = len(input_arr)
for k in input_arr:
    print(k) 
# Khởi tạo L. Mỗi phần tử ban đầu có độ dài dãy con tăng là 1 (chính nó)
L = [1] * n 

# Duyệt qua từng phần tử của mảng
for i in range(n):
    # Duyệt qua các phần tử đứng trước input_arr[i]
    for j in range(i):
        # Nếu input_arr[i] lớn hơn input_arr[j], 
        # nghĩa là input_arr[i] có thể nối vào dãy con tăng kết thúc tại input_arr[j]
        if input_arr[i] > input_arr[j]:
            # Cập nhật L[i]:
            # L[i] sẽ là giá trị lớn nhất giữa giá trị hiện tại của L[i] 
            # và (độ dài dãy con tăng kết thúc tại j + 1)
            L[i] = max(L[i], L[j] + 1)

# Độ dài dãy con tăng dài nhất sẽ là giá trị lớn nhất trong mảng L
max_length_lis = 0
if n > 0: # Đảm bảo mảng không rỗng
    max_length_lis = max(L)

print("Mảng L (độ dài dãy con tăng kết thúc tại mỗi vị trí):", L)
print("Độ dài của dãy con tăng dài nhất:", max_length_lis)
 # Cách 2 : Tìm dãy con tăng liên tiếp có độ dài lớn nhất với 1 vòng lặp
 # Độ dài Dãy Con Tăng Liên Tiếp Dài Nhất", nơi các phần tử phải liền kề nhau.
 
arr = [1, 2 ,2 ,2 ,3, 4 ,3, 4]  
cur = 1
res = 1
for l in range(1,n):
    if arr[l] > arr[l-1]:
        cur += 1
    else:
        cur = 1
    res = max(res,cur)
print(f'Độ dài dãy con tăng liên tiếp 1 vòng lặp là {res}')
print('Mảng kết quả 1 vòng lặp là:', arr)


max_current = 0
max_global = -10^9
for k in range(1,n):
    max_current = max(input_arr[k], max_current+ input_arr[k])
    max_global = max(max_current,max_global)
    
print(f'Tổng lớn nhất của dãy con tăng là {max_global}')


# Tìm dãy con liên tiếp kết hợp tìm kiếm nhị phân

arr_bnr  = [-1, -3, 5, -4, 3, -6, 9, 2]
tails = []
for r in arr_bnr:
    left = 0
    right = len(tails)
    while left < right:
        mid = (right+left) //2
        if(r > tails[mid]):
            left = mid +1
        else:
            right = mid
            
    if left == len(tails):
        tails.append(r)
    else:
        tails[left] = r
print(tails)
            
    