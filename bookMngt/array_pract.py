# Đảo ngược mảng
ar = [1,2,3,4]
ar1 = [1] * len(ar) 
for i in range(len(ar)-1,-1,-1):
    ar[i] = ar[len(ar)-1-i]
    
print(ar)
    