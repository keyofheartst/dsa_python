# 1. Cho trước mảng số nguyên 
# A đã sắp xếp tăng dần.
# 
# Yêu cầu: Hãy loại bỏ các phần tử trùng lặp trong dãy và đưa ra độ dài của dãy mới?
# phân tích bài toán
# input : mảng , tính chất : đã sắp xếp -> các phần tử trùng lặp sẽ nằm ngay cạnh nhau
# sử dụng 2 con trỏ tuyến tính để tìm và xóa
# Vòng lặp : slow sẽ bắt đầu từ 0, mỗi lần gặp trùng thì hoán đổi và tăng slow lên
# thì cùng 1 phần tử sẽ bị xóa nhầm
# nếu phát hiện trùng thì thực hiện xóa luôn phần tử ở vị trí fast tiến hành tăng slow lên

def slow_fast_pointer(arr):
    sl1 = 0
    if len(arr) == 1:
        lenght = 1
        
    for fst1 in range(1,len(arr)):
        if arr[sl1] != arr[fst1]: 
            sl1 += 1
            arr[sl1] = arr[fst1]
        
    return sl1+1
    
    
arr_input = [1,2,2,3]
print("Kết quả độ mảng khi loại phần tử trùng lặp là :")
print(slow_fast_pointer(arr_input))
# Mảng không sắp xếp



 