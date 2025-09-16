# 1. Dạng Cơ Bản: Tìm Chuỗi Con/Mảng Con Dài Nhất/Ngắn Nhất Thỏa Mãn Điều Kiện Đơn Giản
# Bài 1: Longest Substring Without Repeating Characters (LeetCode 3)
# Mô tả: Tìm độ dài của chuỗi con dài nhất mà không có bất kỳ ký tự lặp lại nào.
# 
# Gợi ý: Sử dụng một set hoặc hash map (dictionary) để theo dõi các ký 
# tự hiện có trong cửa sổ. 
# Khi một ký tự lặp lại được tìm thấy, thu hẹp cửa sổ từ bên trái cho đến 
# khi không còn trùng lặp. Cập nhật độ dài tối đa sau mỗi lần right di chuyển.

def longest_substr_no_duplicate(str_input:str) -> int:
    n = len(str_input)
    if n < 2 :
        return str_input
    left = 0
    set_substr = set()
    str_result = ""
    max_sub_str = -1
    for right in range(n):
        while str_input[right] in set_substr:
            set_substr.remove(str_input[left])
            left += 1
        set_substr.add(str_input[right])
        max_sub_str = max(max_sub_str, right-left+1)
        str_result = str(set_substr)
    return max_sub_str

print(longest_substr_no_duplicate("abcdabcddefgh"))
        
