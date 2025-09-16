my_list = []
n = int(input("Nhập số lượng phần tử: "))
for i in range(n):
    element = int(input(f"Nhập phần tử thứ {i+1}: "))
    my_list.append(element)
           
print("List đã nhập:", my_list)
for i in range(0,n):
    if(my_list[i]>0):
        print(f"Số nguyên dương đầu tiên của list là {my_list[i]} ")
    else:
        print("List không có số nguyên dương nào")
        

max_negative = None

for i in my_list:
    if(i<0):
        if(max_negative is None or i>max_negative):
            max_negative = i
if max_negative is not None:
    print(f"Số âm lớn nhất trong list là {max_negative} ")
       