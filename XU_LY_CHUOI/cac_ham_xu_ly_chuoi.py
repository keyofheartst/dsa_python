# Capitalize() in hoa chữ đầu tiên
str_cap = "hi"
str_cap = str_cap.capitalize();
print(str_cap)
# Count : đếm xem có bao nhiêu kí tự có trong chuỗi
str_count = "Hello world"
str_ip = "l"
num_count = str_count.count(str_ip,0,len(str_count))
print(num_count)
# Encode : mã hóa chuỗi
str_encode = "abc"
str_out_encode = str_encode.encode("UTF-8","strict")
print(str_out_encode)
str_decode = str_out_encode.decode("UTF-8","strict")
print(str_decode)

# Find tìm kiếm 1 chuỗi trong 1 chuỗi, hoặc trong 1 khoảng chuỗi (start end index)
# trả về vị trí bắt đầu tìm được và -1 nếu không tìm thấy
str_find = str_count.find("l",len(str_count),0)
print(str_find)

# chứa các chỉ số (0, 1, 2)
print(slice(3))

# chứa các chỉ số (1, 3)
print(slice(1, 5, 2))