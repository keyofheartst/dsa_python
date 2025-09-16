from book_service import *
#1. Tìm Vị Trí Chèn Phần Tử 
# Bài toán: Cho một mảng đã được sắp xếp và một giá trị đích.
# Nếu giá trị đích được tìm thấy trong mảng, trả về chỉ số của nó.
# Nếu không, trả về chỉ số mà nó sẽ được chèn vào để duy trì thứ tự sắp xếp.
# Tình huống thực tế: Tính năng tự động hoàn thành (autocomplete) khi tìm kiếm,
# xác định vị trí đặt một giá trị mới vào một tập dữ liệu đã được sắp
    
    #b1 :
     # - input : String giá trị cần chèn
     # - ouput : List kết quả sau khi thực hiện chèn
    #b2 : kiểm tra phần tử có trong list không - sử dụng binary search vì mảng đã sắp xếp rồi,
          #nếu có trả về vị trí,không thì chèn vào vị trí theo thứ tự sắp xếp
          #để chèn vào vị trí đúng
     # ý tưởng là tìm phần tử ở giữa mảng (mid) so sánh với phần tử cần chèn để quyết định
     # sẽ duyệt danh sách phía trái hay phía phải của mid
     # ví dụ mảng [1,2,3,5,6,7] phần tử cần chèn là 4, mid = 5
     # so sánh 5>4 vậy duyệt từ 0 -> phần tử thứ mid-1, làm tương tự khi có keyword trong mảng
     #b3:pseudocode  code
        # inputs = inputs.sort()
        # mid = len/2
        # inputs[mid] = keyword  return mid
        # if(input[mid] < keyword) for i in (mid,end) i++ else j in (mid,start) j--
lstInput = [0,1,5,9,11,35,49]
isrt_elm = 8
pv = len(lstInput)//2
# Tìm vị trí chèn thích hợp
if isrt_elm <= lstInput[pv]:  # Chèn vào nửa đầu danh sách
    for i in range(len(lstInput)):  
        if lstInput[i] > isrt_elm:  # Tìm vị trí phù hợp để chèn
            lstInput = lstInput[:i] + [isrt_elm] + lstInput[i:]
            break
else:  # Chèn vào nửa sau danh sách
    for j in range(pv, len(lstInput)):  
        if lstInput[j] > isrt_elm:
            lstInput = lstInput[:j] + [isrt_elm] + lstInput[j:]
            break

print(lstInput)
        