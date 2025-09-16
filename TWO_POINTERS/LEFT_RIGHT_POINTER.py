# Cho một dãy số nguyên gồm n phần tử a_{i} (n\leq 10^{5},|a_{i}|\leq 10^{9})
# được sắp xếp không giảm. Hãy in ra hai vị trí thuộc dãy a sao cho
# tổng của hai phần tử ở vị trí đó bằng số nguyên k cho trước.
# Nếu không có hai vị trí nào thỏa mãn in ra “-1 -1”.
# Phân tích :
# 1. Input : mảng số nguyên n phần tử (có thể null) đã sắp xếp tăng dần, 1 số nguyên k
# 2. Yêu cầu : Tìm ra vị trí của 2 phần tử mà tổng của chúng = k
# 3. Output : vị trí của 2 phần tử hoặc -1 -1 nếu không tìm thấy (return list [int])
# 4. Các trường hợp :
# - th1: n <2 return "-1, -1"
# - th2 : n>=  2  , chọn left = 0, right = n -1, vòng lặp while
#  nếu a[left] + a[right] < k :
#	left +=1
#  ngược lại : right -= 1;
def find_pair_number_by_target(arr, k):
    n = len(arr)
    if n < 2:
        return arr
    # nên khởi tạo left và right sau if đầu tiên để nếu mảng không thỏa mãn thì
    # không tốn bộ nhớ lưu trữ left và right
    left = 0
    right = n-1
    while left < right :
        sum_elm = arr[left] + arr[right]
        if sum_elm < k:
            left += 1
        elif sum_elm > k:
            right -= 1 
        else:
            return  [left,right] 
    return [-1,-1]

arr1 = [1,2,3,4,5]
arr2 = [1,2]
arr3 = [1]
arr4 = []
print('kết quả là :')
print(find_pair_number_by_target(arr2,7))


def merge_odered_arr(arr_first, arr_second):
    n = len(arr_first)
    m = len(arr_second)
    result = []
    left = 0
    right = 0
    if len(arr_first) == 0 and len(arr_second)==0:
        return result
    elif len(arr_first) == 0:
        return arr_second
    elif len(arr_second) == 0 :
        return arr_first
    
    while left < n and right < m:
        if arr_first[left] < arr_second [right]:
            result.append(arr_first[left])
            left += 1
        else:
            result.append(arr_second[right])
            right += 1
    while left < n:
        result.append(arr_first[left])
        left += 1
    while right < m:
        result.append(arr_second[right])
        right += 1
            
    return result
arr_1 = [1,2,3,5]
arr_2 = [2,3,4,6]
arr_3 = []
arr_4 = [1,2]
arr_5 = [3,4]
arr_6 = []
arr_7= []
arr_8 = []
arr_9 = [1,3,4]
arr_10 = [2,2,5,6]
print(merge_odered_arr(arr_9,arr_10))

    


# đảo ngược chuỗi dùng 2 con trỏ
def reverse_string(str_input):
    if len(str_input) < 2:
        return str_input
    arr_input = list(str_input)
    left,right = 0, len(str_input)-1
    while left < right :
        arr_input[left], arr_input[right] = arr_input[right], arr_input[left]
        left += 1
        right -= 1
    return ''.join(arr_input)
    
print(reverse_string('abc'))


# 1. Khái niệm cơ bản
# Left–Right Pointer là kỹ thuật sử dụng hai con trỏ:
# 
# left: bắt đầu từ đầu mảng hoặc chuỗi
# right: bắt đầu từ cuối mảng hoặc chuỗi
# Hai con trỏ này di chuyển vào trong để xử lý dữ liệu theo điều kiện cụ thể.
# 
# 🔍 2. Khi nào dùng kỹ thuật này?
# Kỹ thuật này rất hiệu quả khi:
# 
# Dữ liệu đã được sắp xếp
# Cần so sánh hai đầu để tìm cặp thỏa mãn điều kiện
# Cần duyệt đối xứng (ví dụ kiểm tra chuỗi đối xứng)
# Cần đảo ngược mảng hoặc chuỗi tại chỗ

# 1. Đảo ngược mảng hoặc chuỗi
# với mảng thì duyệt 2 con trỏ
# Với chuỗi thì có 2 lựa chọn mà không dùng hàm
# C1. tạo ra chuỗi mới (vì string là Immutable), chuỗi mới = chuỗi mới + i
# C2 . Chuyển chuỗi về list xong làm như với list
# C2 sẽ tối ưu hơn vì C1 mất nhiều không gian lưu tại mỗi lần lặp sẽ tạo ra chuỗi mới
def reverse_input(arr, str_input):
    l_ar = 0
    r_ar = len(arr)-1
    if r_ar = 1:
        return arr
    while l_ar <= r_ar:
        (arr[l_ar], arr[r_ar]) = (arr[r_ar], arr[l_ar])
        l_ar += 1
        r_ar -= 1
    return arr
ar = [1,2,3]
print(f'Mảng sau đảo ngược là:')
print(reverse_input(ar,''))

# 2. Trộn 2 mảng đã sắp xếp vào 1 mảng sắp xếp
# Cho hai dãy số nguyên a và b lần lượt gồm n và m phần tử
# được sắp xếp không giảm (n, m\leq 10^{5}; |a_{i}|, |b_{i}|\leq 10^{9}).
# Hãy ghép hai dãy trên thành một dãy mới c sao cho
# các phần tử trong dãy c được sắp xếp không giảm
# Phân tích bài toán:
# Input : có 2 mảng đã sắp xếp
# Output : mảng sắp xếp từ 2 mảng ban đầu
# Giải pháp vì 2 mảng đã sắp xếp nên phương án tối ưu nhất là cách mà không phải sắp xếp lại mảng
# Không gian lưu trữ : ta sẽ dùng thêm 1 mảng mới để lưu kết quả 2 mảng kia
# không gian sẽ là 0(tổng) = 0(n+m)
# vì ta không biết trước mảng nên cứ mặc định lấy 1 mảng làm mảng duyệt
#  left = 0 của array1, right = 0 của array2, nên đặt right từ 0 vì mảng đã sắp xếp
# tiến hành so sánh nếu left < right thì thêm left vào mảng và tăng left lên
# ngược lại nếu left> rigth thì thêm right vào và tăng right lên lặp lại cho đến hết mảng


