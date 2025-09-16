from Quick_Sort import *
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

def isomorphic_string(str1:str, str2: str) -> bool:
    if len(str1) != len(str2):
        return False
    d_str1_to = {}
    d_str2_to = {}
    for char1, char2 in zip(str1,str2):
        if char1 in (d_str2_to):
            if d_str2_to[char1] != char2:
                return False
        else:
            d_str2_to[char1] = char2
        
        if char2 in (d_str1_to):
            if d_str1_to[char2] != char1:
                return False
        else:
            d_str1_to[char2] = char1
    return True
# Kiểm tra từ đồng âm : silent <-> listen <-> tnelis...
def anagram_check(str_source:str, str_dest:str) -> bool:
    if len(str_source) != len(str_dest):
        return False
    # Bước 1: Kiểm tra độ dài. Từ đồng âm phải có cùng độ dài.
    if len(str_source) != len(str_dest):
        return False

    # Bước 2: Sử dụng từ điển để lưu tần suất ký tự.
    # collections.Counter là một cách tiện lợi để làm điều này.
    # Nó sẽ tạo ra một từ điển có các ký tự làm khóa và tần suất làm giá trị.
    count_source = collections.Counter(str_source)
    count_dest = collections.Counter(str_dest)

    # Bước 3: So sánh hai từ điển tần suất.
    # Nếu chúng giống hệt nhau (cùng khóa và cùng giá trị cho mỗi khóa), thì là từ đồng âm.
    return count_source == count_dest
def anagram_check_by_sorting(str_source:str, str_dest:str) -> bool:
    if len(str_source) != len(str_dest):
        return False
    sorted_source = "".join(sorted(str_source))
    sorted_dest = "".join(sorted(str_dest)) 
    return sorted_source == sorted_dest

# Bài toán yêu cầu tìm vị trí xuất hiện đầu tiên của chuỗi pattern trong chuỗi text.
# Nếu pattern không xuất hiện trong text,
# chúng ta sẽ trả về một giá trị đặc biệt (ví dụ: -1 hoặc None).


# Mapping pattern <-> words
print("Mapping Pattern")
print(match_pattern("abba", "dog cat cat dog"))  # True
print(match_pattern("aba", "dog dog cat"))      # False
print(match_pattern("aaaa", "dog dog dog dog"))  # True
print(match_pattern("abba", "dog cat cat fish")) # False

# Chuỗi đồng cấu
print("Isomorphic")
print(isomorphic_string("abc","def"))
print(isomorphic_string("aboo","ooba"))
            
# chuỗi đồng âm
print("Anagram")
print(anagram_check_by_sorting("abcd", "dcba"))
print(anagram_check_by_sorting("abce","ecxy"))
# CHI TIẾT CÁCH THUẬT TOÁN CHẠY
# tạo ra đối tượng zip ((a,dog),(b,cat),(a,dog),(b,cat))
# kiểm tra xem a,b,a,b có trong dict d_pattern_to_word không
# vì lần đầu tiên chạy nên dict sẽ chưa có giá trị code sẽ chạy xuống else
# thêm a vào d_pattern_to_word, kết quả {'a','dog'}k
# code chạy xuống if word in d_word_to_pattern:
# kiểm tra xem dog có trong d_word_to_pattern không vì lần đầu chạy nên vào else
# d_word_to_pattern[dog] = 'a'
# quay lại đầu vòng lặp và tiếp tục