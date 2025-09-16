# Đảo ngược mảng và chuỗi
# 1. Đảo ngược mảng
ar = [1,2,3,4]
left = 0
right = len(ar) -1
while left < right:
    (ar[left], ar[right]) = (ar[right], ar[left])
    left = left + 1
    right = right - 1
    
print(ar)

# 2. Đảo ngược chuỗi
str_input = "a b c"
str_out = ""
for i in str_input:
    str_out = i + str_out
    
print(str_out)

# Đảo ngược chuỗi dùng hàm hỗ trợ
str_reverse = "abc"
str_rs = ''.join(reversed(str_reverse))
print(str_rs)