# 4.1. Kiểm tra ký tự duy nhất trong chuỗi
str_input1 = "hello"
dct_rs = {}
for ch in str_input1:
    if ch not in dct_rs:
        dct_rs[ch] = 0
    dct_rs[ch] += 1
print(dct_rs)

        