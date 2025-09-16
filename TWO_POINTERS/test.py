def remove_duplicates(arr):
    # Kiểm tra trường hợp mảng rỗng
    if not arr:
        return 0

    # Khởi tạo con trỏ "slow" (hoặc "write_pointer")
    # Con trỏ này sẽ trỏ đến vị trí tiếp theo mà một phần tử duy nhất sẽ được ghi vào.
    # Ban đầu, phần tử đầu tiên (arr[0]) luôn là duy nhất, nên vị trí ghi tiếp theo là 1.
    slow = 0 

    # Con trỏ "fast" (hoặc "read_pointer") sẽ duyệt qua tất cả các phần tử của mảng.
    # Nó bắt đầu từ chỉ số 1 vì chúng ta đã coi arr[0] là duy nhất.
    for fast in range(1, len(arr)):
        # So sánh phần tử tại vị trí "fast" với phần tử tại vị trí "slow".
        # Nếu chúng KHÁC nhau, điều đó có nghĩa là arr[fast] là một phần tử duy nhất mới.
        if arr[slow] != arr[fast]:
            # Đầu tiên, tăng con trỏ "slow" lên 1.
            # Vị trí mới của "slow" chính là nơi mà phần tử duy nhất mới này sẽ được đặt.
            slow += 1
            
            # Sau đó, ghi đè giá trị từ arr[fast] vào vị trí mới của arr[slow].
            # Đây là thao tác "move-to-front" hoặc "overwrite" các phần tử duy nhất.
            arr[slow] = arr[fast]
        
        # Nếu arr[slow] == arr[fast] (nghĩa là tìm thấy phần tử trùng lặp):
        # Chúng ta không làm gì với con trỏ "slow".
        # Chỉ cần để con trỏ "fast" tiếp tục di chuyển để tìm phần tử khác.
        # Giá trị trùng lặp arr[fast] sẽ bị bỏ qua (và có thể bị ghi đè sau này).

    # Sau khi vòng lặp kết thúc, con trỏ "slow" sẽ trỏ tới chỉ số của phần tử DUY NHẤT cuối cùng.
    # Vì chỉ số bắt đầu từ 0, độ dài của mảng mới (chứa các phần tử duy nhất) sẽ là slow + 1.
    return slow + 1

# --- Test với ví dụ của bạn ---
arr_input = [1, 2, 2, 3]
print(f"Mảng gốc: {arr_input}")
new_length = remove_duplicates(arr_input)
print(f"Độ dài mảng sau khi loại bỏ trùng lặp: {new_length}")
print(f"Mảng sau khi xử lý (các phần tử duy nhất ở đầu): {arr_input[:new_length]}") # Chỉ in phần có ý nghĩa

print("\n--- Test với ví dụ khác ---")
arr_input_2 = [1, 1, 1, 2, 2, 3, 4, 4, 5]
print(f"Mảng gốc: {arr_input_2}")
new_length_2 = remove_duplicates(arr_input_2)
print(f"Độ dài mảng sau khi loại bỏ trùng lặp: {new_length_2}")
print(f"Mảng sau khi xử lý (các phần tử duy nhất ở đầu): {arr_input_2[:new_length_2]}")

print("\n--- Test với mảng chỉ có 1 phần tử ---")
arr_input_3 = [7]
print(f"Mảng gốc: {arr_input_3}")
new_length_3 = remove_duplicates(arr_input_3)
print(f"Độ dài mảng sau khi loại bỏ trùng lặp: {new_length_3}")
print(f"Mảng sau khi xử lý (các phần tử duy nhất ở đầu): {arr_input_3[:new_length_3]}")

print("\n--- Test với mảng rỗng ---")
arr_input_4 = []
print(f"Mảng gốc: {arr_input_4}")
new_length_4 = remove_duplicates(arr_input_4)
print(f"Độ dài mảng sau khi loại bỏ trùng lặp: {new_length_4}")
# print(f"Mảng sau khi xử lý (các phần tử duy nhất ở đầu): {arr_input_4[:new_length_4]}") # Sẽ lỗi nếu new_length_4 là 0