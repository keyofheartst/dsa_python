# Given a = "banana", print the count of each character.
a = "banana"
lst = list(a)
n = len(lst)
freq = [0] * n
for i in range(n):
    if lst[i] in (a):
        freq[i] += 1
print(freq)

# Print the max of a list without using the max() function.
# List = [92, 3, 23, 2, 21]

lst  = [92, 3, 23, 2, 121]
n = len(lst) 
max_elm = lst[0]
for i in range(n):
    if lst[i] > max_elm:
        max_elm = lst[i]
print(max_elm)
    