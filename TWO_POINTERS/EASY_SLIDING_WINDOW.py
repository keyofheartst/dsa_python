# Maximum sum of a subarray of size k
# Smallest window containing 0, 1 and 2 (
#     Input S = 10212
#     Output: 3
#     Explanation: The substring 102 is the smallest substring
# Check if Permutation of Pattern is Substring
# Count Strictly Increasing Subarrays
# Remove Consecutive Characters
# Maximum sum of subarray <= x

def max_sum_sub_arr_size_k(arr:list, k: int)-> int:
    n = len(arr)
    if n < k:
        return -1
    current_sum = sum(arr[:k])
    max_sum = current_sum
    for i in range(k,n):
        current_sum = current_sum + arr[i] - arr[i-k]    
        max_sum = max(max_sum, current_sum)
    return max_sum
# print('Maximum sum of a subarray of size k is : ')
# arr_input = [1,3,5,6,7,9]
# #arr_input = [0,1,5,2,8,3]
# print(max_sum_sub_arr_size_k(arr_input,3))

def smallest_wd_contain_012(str_input: str) -> int:
    n = len(str_input)
    if n < 3:
        return -1

    left = 0
    min_length = float('inf')
    word_in_char = {'0': 0, '1': 0, '2': 0}
    count = 0  # số lượng ký tự '0','1','2' đã đủ
    # Chạy cửa sổ phải từ đầu từ cuối, kiểm tra từng phần tử
    # right xem có trong Dict(phần tử xét có phải 0,1,2)
    # nếu phần tử right đang xét là 0,1,2 mà giá trị trong Dict là 0 thì tăng biến đếm lên
    # và tăng dict value lên 1
    for right in range(n):
        char = str_input[right]
        if char in word_in_char:
            if word_in_char[char] == 0:
                count += 1
            word_in_char[char] += 1
        # Xử lý cửa sổ trái
        # nếu biến đếm = 3 (số lượng ký tự 0,1,2 đã đủ)
        # tính lenght
        # vì bài toán cần tìm kiếm min nên tiếp tục tìm kiếm, cách thực hiện là thu hẹp
        # left : xóa left giảm value trong dict, giảm count
        while count == 3:
            min_length = min(min_length, right - left + 1)
            left_char = str_input[left]
            if left_char in word_in_char:
                word_in_char[left_char] -= 1
                if word_in_char[left_char] == 0:
                    count -= 1
            left += 1

    return min_length if min_length != float('inf') else -1
    
print('Smallest window include 0,1,2')
str_1 = "01abc2ab01cdef210"
print(smallest_wd_contain_012(str_1))

# input : list
# int : k
# output : int (sum)
# The largest sum of element on a given segment k
def max_sum_element_segment_k(arr_input, k):
    n = len(arr_input)
    if n<k:
        return -1
    s_max = s_current= sum(arr_input[:k])
    
    for i in range(k, n):
        s_current = s_current + arr_input[i] - arr_input[i-k]
        s_max = max(s_max, s_current)
    return s_max

print('The largest sum of element on a given segment k is: ')
arr_1 = [1,2,3,4,5,6]
arr_2 = [1,2]
print(max_sum_element_segment_k(arr_1, 3))

# The max'average of element on given segment k
def max_avg_element_segment_k(arr_avg, k):
    n = len(arr_avg) 
    if n < k:
        return -1
    s_avg = s_slide = sum(arr_avg[:k])
    
    for i in range(k, n):
        s_slide = s_slide + arr_avg[i] - arr_avg[i-k]
        s_avg = max(s_avg, s_slide)
    return s_avg/k

print('Max of Average in segment k for array lenght n is:')
arr_3 = [1,2,3,4,5,6]
arr_4 = [1,2]
print(max_avg_element_segment_k(arr_3,3))

# Với mỗi đoạn con độ dài k, đếm số phần tử lớn hơn x.

def count_greater_than_x(arr_greater, k, x):
    n = len(arr_greater)
    if n<k:
        return []
    result = []
    count = 0
    for i in range(k):
        if arr_greater[i]> x:
            count += 1
    result.append(count)
    for i in range(k, n):
        # loại bỏ phần tử đã xét ở đầu mút trượt cửa sổ
        if arr_greater[i - k] > x:
            count -= 1
        if arr_greater[i] > x:
            count += 1
        result.append(count)

    return result
print(f'Count x that greater any element in list input in each k segment')
arr_5 = [1,5,8,2,7]
print(count_greater_than_x(arr_5,3,4))

# Với mỗi đoạn con độ dài k, đếm số phần tử lớn hơn x.
def count_equal_x_segment_k(arr_equal, k, x):
    n = len(arr_equal)
    if n < k:
        return []
    result = []
    count = 0
    for i in range(k):
        if arr_equal[i] == x:
            count += 1
    result.append(count)
    
    for i in range(k, n):
        if arr_equal[i-k] == x:
            count -= 1
        if arr_equal[i] == x:
            count += 1
        # Trường hợp đoạn con có rất nhiều phần tử trùng lặp
        # ta thực hiện mỗi lần kiểm tra tiến hành đưa vào mảng ngay
        # nếu đẩy ra ngoài vòng for thì sẽ xảy ra tình huống bị offset cho nhau
        result.append(count)
    return result
print('Number of element that equal x in each segment with leght k in list is')
arr_6 = [1,4,5,4,8,7,9]
arr_7 = [1,2,3,4,5]
print(count_equal_x_segment_k(arr_7,3,4))
# kết quả của mảng sẽ ra là [1,0] ,thực tế có 4 đoạn mà xuất hiện x
# kết quả của 4 đoạn là [1,0,1-1] tại sao vậy??

# Tìm phần tử lớn nhất trên từng đoạn con
# Input: nums = [1,3,-1,-3,5,3,6,7], k = 3
# Output: [3,3,5,5,6,7]

def maxSlidingWindow(self, nums, k):
    """
    :type nums: List[int]
    :type k: int
    :rtype: List[int]
    """
    max_sliding = 0
    result = []
    n = len(nums)
    for i in range(k):
        if nums[i] > max_sliding:
            max_sliding = nums[i]
        
    result.append(max_sliding)
    for i in range(k,n):
        if max_sliding <= nums[i]:
            max_sliding = nums[i]
        result.append(max_sliding)
    return result


    
# Given two strings s1 and s2, return true if s2 contains a permutation of s1,
# or false otherwise.
# In other words, return true if one of s1's permutations is the substring of s2.
# Example 1:
# Input: s1 = "ab", s2 = "eidbaooo"
# Output: true
# Explanation: s2 contains one permutation of s1 ("ba").
# Example 2: Input: s1 = "ab", s2 = "eidboaoo"
# Output: false

def permutation_string(str1:str, str2:str) -> bool:
    