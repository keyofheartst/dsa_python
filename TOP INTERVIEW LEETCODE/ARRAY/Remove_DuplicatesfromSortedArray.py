# https://leetcode.com/explore/featured/card/top-interview-questions-easy/92/array/727/

arr_input = [1,1,2,2,3,3,4,4,5,6,6,7]
n = len(arr_input) -1
slow = 0
fast = 0
while fast < n:
    if arr_input[slow] == arr_input[fast]:
        fast += 1
    else:
        (arr_input[slow], arr_input[fast]) = (arr_input[fast], arr_input[slow])
        slow = fast + 1
        fast += 2
        
print(arr_input)
    