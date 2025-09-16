numbers = [1, 2, 3, 6, 2,3]
x = int(input("Nhập số cần tìm "))
length = len(numbers)
idx = 0

found = False   

for j in range(length - 1, -1, -1):
    if  numbers[j] == x:
        print(f"Vị trí tìm thấy: {j}")
        found = True
        break
else:
    print("Không tìm thấy")
    
tong = 0
for i in range(length):
    tong += numbers[i]
    
print(f"Tổng giá trị trung bình :{tong/length}")
    
isOrder = True
for k in range(length-1):
    if numbers[k] > numbers[k+1]:
        isOrder = False
        break  

if isOrder:
    print("Mảng là mảng tăng dần")
else:
    print("Mảng không tăng dần")

r = -1
for m in range(1,length-1):
    if(numbers[m] == numbers[m-1] * numbers[m+1]):
        r = m
print (f"giá trị cần tìm là: {r}")


        
temp = None
for l in range(length-1):
    swapped = False
    for h in range(length -1):
        if numbers[h] > numbers[h+1]:
            temp = numbers[h] 
            numbers[h] = numbers[h+1]
            numbers[h+1] = temp
            swapped = True
    if not swapped:  # Nếu không có hoán đổi nào, dừng sớm
        break
        

for num in numbers:  
    print(num)


        