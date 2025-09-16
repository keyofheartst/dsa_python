# Ý tưởng cốt lõi của Quy hoạch động là gì?
# Quy hoạch động dựa trên hai nguyên tắc chính:
# 
# Tối ưu cấu trúc con (Optimal Substructure):
# Nghĩa là lời giải tối ưu của một bài toán lớn có thể được xây dựng từ lời giải tối ưu của
# các bài toán con của nó. Ví dụ, để tìm đường đi ngắn nhất từ A đến C thông qua B,
# bạn cần tìm đường đi ngắn nhất từ A đến B, sau đó tìm đường đi ngắn nhất từ B đến C.
# 
# Các bài toán con gối nhau (Overlapping Subproblems): Nghĩa là khi giải bài toán lớn,
# bạn sẽ gặp lại các bài toán con giống nhau nhiều lần.
# Thay vì tính toán lại mỗi khi gặp, bạn sẽ lưu trữ kết quả của chúng và sử dụng lại khi cần.
# Đây chính là điểm khác biệt quan trọng giữa quy hoạch động và
# các phương pháp khác như chia để trị (Divide and Conquer).


