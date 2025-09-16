numbers = [1, 2, 3, 6, 2,3]
r = -1
length = len(numbers)
evenTmp = None
oddTmp = None
for m in range(length-1):
    for i in range(length-1):
        if(numbers[i]%2 ==0):
            evenTmp = numbers[i]
            numbers[i] = numbers[0]
            numbers[0] = evenTmp
            i = i+1
        else:
            oddTmp = numbers[i]
            numbers[i] = numbers[length-1]
            numbers[length-1] = oddTmp
            
        
for num in numbers:
    print(num)