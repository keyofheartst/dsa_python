# 1. Tìm kiếm một phần tử cụ thể trong danh sách
# Đây là dạng cơ bản nhất của tìm kiếm tuyến tính.
# 
# Mô tả: Viết hàm tìm kiếm một giá trị x trong một danh sách (list) cho trước.
# Nếu tìm thấy, trả về chỉ số (index) của phần tử đó; nếu không tìm thấy,
# trả về một giá trị đặc biệt (ví dụ: -1).
lstInput = [1,4,6,9,2,4,-3,-9,-1]
x = 4
lstResult = []
for i in range(len(lstInput)):
    if(lstInput[i] == x):
        lstResult.append(i)
if(len(lstResult)>0):
    print(f"Tìm thấy {x} tại vị trí {lstResult}")
else:
    print(f"Không tìm thấy {x} trong mảng")
    
# 2. Đếm số lần xuất hiện của một phần tử
# Mô tả: Viết hàm đếm xem một phần tử x xuất hiện bao nhiêu lần trong danh sách.
count = 0
for j in range(len(lstInput)):
    if(lstInput[j] == x):
        count = count + 1
print(f"Số lần xuất hiện {x} trong danh sách là {count}")

# 3. Tìm kiếm tất cả các chỉ số của một phần tử
# Mô tả: Viết hàm tìm kiếm tất cả các chỉ số mà phần tử x xuất hiện trong danh sách.
# Kết quả trả về là một danh sách các chỉ số.
lstCountIdx = []
for q in range(len(lstInput)):
    if(lstInput[q] == x):
        lstCountIdx.append(q)
print(f"Các vị trí xuất hiện {x} trong danh sách là {lstCountIdx}")

# 4. Tìm kiếm phần tử đầu tiên/cuối cùng thỏa mãn điều kiện
# Mô tả: Tìm kiếm phần tử đầu tiên hoặc cuối cùng trong danh sách thỏa mãn một điều kiện nhất định
# (ví dụ: số chẵn đầu tiên, số âm cuối cùng).
# Ví dụ (Tìm số chẵn đầu tiên):
idx = 0
val = 0
for w in range(len(lstInput)):
    if(lstInput[w]%2 == 0):
        idx = w
        val = lstInput[w]
        break
print(f"Số chẵn đầu tiên trong danh sách là {val} tại vị trí {idx}")
# Ví dụ (Tìm số âm cuối cùng):
for e in range(len(lstInput)-1, -1, -1): # range(start, stop, step)
    if(lstInput[e] < 0):
        idx = e
        val = lstInput[e]
        break
print(f"Số âm cuối cùng trong danh sách là {val} tại vị trí {idx}")

# tìm số âm lớn nhất và số âm nhỏ nhất  [1,4,6,9,2,4,-3,-9,-1]
negative_min = None
negative_max = None
for num in lstInput:
    if num < 0:
        if negative_min is None or num < negative_min:
            negative_min = num
        if negative_max is None or num > negative_max:
            negative_max = num

if negative_min is None:
    print("Không có số âm trong danh sách")
else:
    print(f"Số âm nhỏ nhất: {negative_min}")
    print(f"Số âm lớn nhất: {negative_max}")

# tìm số chẵn lớn nhất và số lẻ nhỏ nhất  [1,4,6,9,2,4,-3,-9,-1]
max_even = float('-inf')  # Số chẵn lớn nhất (ban đầu là âm vô cùng)
min_odd = float('inf')    # Số lẻ nhỏ nhất (ban đầu là dương vô cùng)
for t in lstInput:
    if t%2 == 0 :
        if max_even <t:
            max_even = t
    else:
        if t< min_odd:
            min_odd = t
if(max_even != float('inf')):
    print(max_even)
else:
    print("Không có sỗ chẵn nào trong mảng")
if(min_odd != float('-inf')):
    print(min_odd)
else:
    print("Không có sỗ lẻ nào trong mảng")
    