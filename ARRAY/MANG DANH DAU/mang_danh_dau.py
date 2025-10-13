# Given a = "banana", print the count of each character.

a = "banana"
freq1 = {}
for char in set(a):
    freq1[char] = 0

for char in a:
    if char in freq1:
        freq1[char] += 1
    
#print(freq1)

# Đếm tần suất xuất hiện của các số từ 0 đến 9
arr = [1, 3, 5, 3, 7, 1, 9, 5, 3]

arr_freq = [0] * 10
for i in arr:
    arr_freq[i] += 1
    
print(arr_freq)

#Cho một mảng số nguyên, đếm tần suất xuất hiện của mỗi số.
dct_frq = {}
for i in set(arr):
    dct_frq[i] = 0

for i in arr:
    dct_frq[i] += 1
print(dct_frq)

# Kiểm tra xem trong mảng có phần tử nào xuất hiện nhiều hơn 1 lần không.

max_val = max(arr)
mark = [0] * (max_val + 1)
for num in arr:
    mark[num] += 1

# Lấy các phần tử xuất hiện > 1
duplicates = {}
for i in range(len(mark)):
    if mark[i] > 1:
        duplicates[i] = mark[i]
        
print(duplicates)

#Cho một mảng chứa các số từ 1 đến n, nhưng thiếu một số. Tìm số bị thiếu.
mang_so = list(range(0, 9))
max_val = max(arr)
mark = [0] * (max_val + 1)
for i in arr:
    mark[i] += 1
dct_disappear = []
for i in range(len(mark)):
    if mark[i] == 0:
        dct_disappear.append(i)

print(dct_disappear)