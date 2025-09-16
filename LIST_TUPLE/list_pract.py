my_list = []
n = int(input("Nhập số lượng phần tử: "))
max = 0
for i in range(n):
    element = input(f"Nhập phần tử thứ {i+1}: ")
    my_list.append(element)
           
print("List đã nhập:", my_list)
max_value = my_list [0]
for i in my_list:
     if(i< max_value):
        i += 1
     else:
        max_value = i

print("The max of element is :", max_value)
lenght = len(my_list)
a = int(input("Nhập số a: "))
b = int(input("Nhập số b: "))
if(a<b and b<lenght):
    min_value = my_list[a]
    for i in range(a,b+1):
        if(my_list[i] > min_value):
            i += 1
        else:
            min_value = my_list[i]
    print(f"phần tử nhỏ nhất trong đoạn a và b là : {min_value}")
else:
    print("a và b lớn hơn độ dài của list")
    
for i in range(0,lenght):
    if(my_list[i] != my_list[i+1]):
       print(f"Tìm thấy phần tử {my_list[i]} ở vị trí thử {i}")
    else:
       print(f"Không tìm thấy phần tử bằng nhau")
       

    