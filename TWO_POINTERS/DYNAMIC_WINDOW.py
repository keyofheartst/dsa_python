# Tìm chuỗi con có độ dài lớn nhất mà không có ký tự lặp lại
# ý tưởng giải quyết : sử dụng 2 con trỏ left right, left vẫn chạy từ đầu
# nhưng không cố định right, vì right sẽ đóng vai trò mở rộng cửa sổ để khớp với điều kiện
# vì điều kiện chuỗi không có ký tự lặp nên ta sẽ dùng 1 collection để lưu ở đây là Set

def longest_unique_substring(s:str) -> int :
    n = len(str)
    if n<2:
        return n
    max_lenght = 0
    se_char_in_word = set()
    left = 0
    for right in range(s):
        while s[right] in se_char_in_word:
            se_char_in_word.remove(s[left])
            left += 1
        se_char_in_word.add(s[right])
        max_lenght = max(max_lenght, right- left + 1)
    return max_lenght

# Bài 2: Minimum Size Subarray Sum (LeetCode 209)
# Mô tả: Cho một mảng số nguyên dương nums và một số nguyên dương target.
# Trả về độ dài nhỏ nhất của một mảng con liên tục có tổng lớn hơn hoặc bằng target.
# Nếu không có mảng con như vậy, trả về 0
# a [3,5,2,4,1,6,8],  target =7 -> mảng hợp lệ [8] độ dài là 1
# ta cần 1 biến tổng và 1 biến curent_lenght
# mỗi lần dịch chuyển cửa sổ sẽ tính được tổng[left,right] và curent_lenght
# kết quả cuối cùng sẽ là min(min_lenght,curent_lenght)
def min_size_sum_subarr(nums: list, target: int) -> int:
    n = len(nums)
    left = 0
    current_sum = 0
    min_lenght = float('inf')
    for right in range(n):
        current_sum += nums[right]
        while current_sum >= target:
            min_lenght = min(min_lenght, right+1-left)
            current_sum -= nums[left]
            left += 1
    if min_lenght == float('inf'):
        return 0
    else:
        return min_lenght
    
# print("Length of subarray")
# arr_1 = [3,5,2,4,1,6,8]
# print(min_size_sum_subarr(arr_1, 7))

# Bài 3 : Biến thể của bài 2, Đếm số lượng chuỗi con có tổng nhỏ hơn số nguyên dương K

def count_num_subarr_less_k(nums: list, target: int) -> int:
    n = len(nums)
    left = 0
    current_sum = 0
    count = 0
    for right in range(n):
        current_sum += nums[right]
        while current_sum >= target:
            current_sum -= nums[left]
            left += 1
        count += right-left+1
    return count

# print("number of subarray less k")
# arr_1 = [3,5,2,4,1,6,8]
# arr_2 = [1,2,1,2,1,2]
# print(count_num_subarr_less_k(arr_1, 7))     
                
# Bài 4 : Đếm số lượng chuỗi con liên tiếp bằng số nguyên K
# Bài toán này không phù hợp với Sliding vì rất khó để
# có điều kiện đúng đắn về mở rộng và thu hẹp cửa sổ
# Sử dụng PREFIX SUM để giải bài này


