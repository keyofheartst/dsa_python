### ĐỊNH NGHĨA
# Counter là một lớp con của lớp dict trong mô-đun collections của Python.
# Chúng được sử dụng để đếm số lần xuất hiện của các phần tử trong một iterable
# hoặc để đếm tần suất của các mục trong một ánh xạ (mapping).
### ỨNG DỤNG
# Phân tích văn bản: Đếm số lần xuất hiện của từng từ trong một đoạn văn
# để hiểu được tần suất sử dụng của chúng, phục vụ cho các tác vụ xử lý ngôn ngữ tự nhiên. 
# Xử lý và phân tích dữ liệu: Giúp đếm số lần xuất hiện của các giá trị trong
# danh sách hoặc các cấu trúc dữ liệu khác,
# hữu ích cho việc phân tích thống kê hoặc chuẩn bị dữ liệu. 
# Xác định phần tử phổ biến nhất: Sử dụng phương thức most_common()
# để dễ dàng tìm ra các phần tử xuất hiện nhiều nhất trong một tập hợp dữ liệu,
# như những từ khóa hay sản phẩm bán chạy. 
# So sánh và cập nhật tần suất: Cho phép thực hiện các phép toán tập hợp,
# chẳng hạn như trừ các phần tử từ một bộ đếm này sang bộ đếm khác
# bằng phương thức subtract() hoặc cập nhật các phần tử đã có bằng phương thức update(). 
# Đếm trong các tình huống phức tạp: Counter là một lựa chọn hiệu quả hơn
# so với phương thức count() tích hợp của chuỗi khi cần khả năng đếm nâng cao,
# xử lý các tác vụ đếm phức tạp và các chức năng bổ sung như các phép toán tập hợp. 
# Kiểm tra dữ liệu đầu vào: Hữu ích trong việc kiểm tra các đầu vào của người dùng hoặc
# phân tích các tệp nhật ký để theo dõi các sự kiện hoặc lỗi cụ thể.
### CẤU TRÚC
# Counter là cấu trúc dạng dict {key : value} với key là giá trị, value là số lần xuất hiện
# 1. Tạo bộ đếm
from collections import Counter
lst_val = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
cout_lst_val = Counter(lst_val)
dct_val = Counter({1: 2, 2: 3, 3: 1})
str_val = 'Hello'
dct_str_cout = Counter(str_val)
print(cout_lst_val)
# Result : Counter({4: 4, 3: 3, 2: 2, 1: 1})
print(dct_val)
# Keep the result
print(dct_str_cout)

# 2. Truy cập phần tử (giống dict)
ctr = Counter([1, 2, 2, 3, 3, 3])
# Truy cập số lượng phần tử
print(ctr[1])  
print(ctr[2])  
print(ctr[3])  
print(ctr[4]) # (phần tử không có)

# 3. Cập nhập Counter
ctr_upd = Counter([1, 2, 2])

# Adding new elements
ctr_upd.update([2, 3, 3, 3])

print(ctr_upd)  # Counter({2: 3, 3: 3, 1: 1})

# 4. Các hàm phổ biến
# most_common([n])
# Trả về danh sách n phần tử phổ biến nhất và số lượng tương ứng, theo thứ tự giảm dần.
# Nếu không truyền tham số n, nó sẽ trả về tất cả các phần tử.

most_comm = ctr_upd.most_common(1)
print(f'Most commont elemtn is : {most_comm}')