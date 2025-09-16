# Cho dãy A có n (1≤n≤105) phần tử.
# Tính độ dài đoạn con dài nhất chứa các phần tử bằng nhau của dãy A
a1 = [1,2,2,2,3,4,2,4]
result1 = 1
count1 = 1
for i1 in range(1,len(a1)):
    if a1[i1] == a1[i1-1]:
        count1 += 1
        result1 = max(result1, count1)
    else:
        count = 1 # đoạn này để reset count khi không tìm thấy phần từ liên tiếp
    
print(f'độ dài đoạn con dài nhất chứa các phần tử bằng nhau của dãy là {result1}')

#Cho dãy A có n (1≤n≤105) phần tử. Tìm độ dài đoạn con dài nhất chỉ chứa các phần tử dương của dãy A.
    
