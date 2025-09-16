#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'sockMerchant' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER n
#  2. INTEGER_ARRAY ar
import math
import os
import random
import re
import sys

#
# Complete the 'sockMerchant' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER n
#  2. INTEGER_ARRAY ar
#


def sockMerchant(n, ar):
    # Write your code here
    pairs = 0
    visited = [False] * n #Tạo một danh sách (list) có độ dài bằng n (số lượng tất),
    #dùng để đánh dấu xem phần tử tại vị trí đó đã được "xử lý" hay chưa.
    # ví dụ n = 5 mảng sẽ là ar = [False,False,False,False,False]
    # Duyệt qua tất cả các vị trí
    # if not visited[i] tương ứng với if visited[i] == False
    for i in range(n):
        if not visited[i]:
            count = 1
            for j in range(i+1, n):
                if ar[i] == ar[j] and not visited[j]:
                    count += 1
                    visited[j] = True
            pairs += count // 2
    return pairs
        
  
def dictSockMerchant(n, ar):
    # là 1 dict chứa thông tin về số lượng màu tương ứng với tất
    # ví dụ mảng ban đầu là [10,20,10,30,20]
    # thì sau khi duyệt dict color_count sẽ là {10:2, 20:2, 30:1}
    color_count_dict = {}
    num_pair = 0
    for color in ar:
        if color in color_count_dict: # nếu giá trị màu có trong mảng  if color in color_count.keys():
            color_count_dict[color] += 1 # tăng value lên 1
        else:
            color_count_dict[color] += 1 # set value dict element = 1 tiếp tục vòng lặp cho đến hết
    
    # đếm tổng số đôi dựa vào số màu đã phân loại trong dict
    for count in color_count_dict.values():
        num_pair += count//2
        
    return num_pair
        

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    ar = list(map(int, input().rstrip().split()))

    result = sockMerchant(n, ar)

    fptr.write(str(result) + '\n')

    fptr.close()
