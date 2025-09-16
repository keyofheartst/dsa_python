# 2. Tìm chuỗi con chung dài nhất (Longest Common Substring/Prefix)
#     Yêu cầu: Tìm chuỗi con chung dài nhất giữa hai chuỗi hoặc trong một danh sách các chuỗi.
# 
#     Ví dụ:
# 
#     Input: ["flower", "flow", "flight"]
# 
#     Output: "fl"
# 
#     Mục đích: Đánh giá tư duy thuật toán và khả năng xử lý mảng chuỗi.

# Phần 1 : tìm chuỗi nhỏ nhất làm gốc để tiến hành duyệt mảng chuỗi kiểm tra
str_input = ["flower", "flow", "flight"]
str_choice = str_input [0]
for i in str_input:
    if len(str_choice) > len(i):
        str_choice = i
# Duyệt hết mảng chuỗi so sánh từng ký tự của chuỗi được chọn làm mốc (str_choice)
# với tất cả các chuỗi trong mảng chuỗi, khớp kí tự nào thì thêm nó vào kết quả
str_output = "" 
for i in range(0,len(str_choice)-1):
    if str_choice[i] in str_input[i]:
        str_output += str_choice[i]
        
print(str_output)
        

    