# EPAM
# 2. Coding Question: Python/ DSA:
# A. Reverse a string without using reverse function
# B. Write a python program to implement following. Given a pattern and a string.
# If string matches the pattern return true else return false. 
# Ex: 
# Pattern – “abba”, String – “dog cat cat dog” will return true. 
# Pattern – “aba”, String – “dog dog cat” will return false.

# 1. Reverse String
str_input = '123'
str_output = ''
for i in str_input:
    str_output = i + str_output
    
print(str_output)

# Mapping pattern String
# Bài toán yêu cầu kiểm tra xem một chuỗi (string) có khớp với mẫu (pattern) hay không,
# dựa trên ánh xạ 1-1 giữa các ký tự trong pattern và các từ trong string.

def match_pattern(pattern : str , string : str) -> bool:
    words = string.split() # dog cat dog cat -> [dog, cat, dog, cat]
    if len(pattern) != len(words) : # vì là ánh xạ 1-1 nên tương ứng 1 phần tử của pattern sẽ 
        return False # có 1 phần tử trong string, nếu 1 trong 2 vế có nhiều hơn thì k khớp
    # tạo ra 2 dict để lưu cặp giá trị và ánh xạ
    d_pattern_to_word = {}
    d_word_to_pattern = {}
    # hàm zip là hàm ghép cặp các phần tử tương ứng
    # thành 1 cặp dạng tupple từ các iterate đầu vào
    # nguyên tắc ghép sẽ dạng ánh xạ theo index
    # ví dụ a = ("John", "Charles", "Mike")
    # b = ("Jenny", "Christy", "Monica", "Vicky")
    # 
    # x = zip(a, b)
    # 
    # #use the tuple() function to display a readable version of the result:
    # 
    # print(tuple(x))  (('John', 'Jenny'), ('Charles', 'Christy'), ('Mike', 'Monica'))
    
    for char, word in zip(pattern, words): 
        if char in (d_pattern_to_word): 
            if d_pattern_to_word[char] != word:
                return False
        else:
            d_pattern_to_word[char] = word
        if word in d_word_to_pattern:
            if d_word_to_pattern[word] != char:
                return False
        else:
            d_word_to_pattern[word] = char
    return True

print(match_pattern("abba", "dog cat cat dog"))  # True
print(match_pattern("aba", "dog dog cat"))      # False
print(match_pattern("aaaa", "dog dog dog dog"))  # True
print(match_pattern("abba", "dog cat cat fish")) # False


            
# CHI TIẾT CÁCH THUẬT TOÁN CHẠY
# tạo ra đối tượng zip ((a,dog),(b,cat),(a,dog),(b,cat))
# kiểm tra xem a,b,a,b có trong dict d_pattern_to_word không
# vì lần đầu tiên chạy nên dict sẽ chưa có giá trị code sẽ chạy xuống else
# thêm a vào d_pattern_to_word, kết quả {'a','dog'}k
# code chạy xuống if word in d_word_to_pattern:
# kiểm tra xem dog có trong d_word_to_pattern không vì lần đầu chạy nên vào else
# d_word_to_pattern[dog] = 'a'
# quay lại đầu vòng lặp và tiếp tục

