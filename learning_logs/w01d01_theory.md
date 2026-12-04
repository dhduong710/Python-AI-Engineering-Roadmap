1. Python interpreter là gì? Sự khác nhau giữa REPL và script mode?
Python là chạy thông dịch, chứ không phải biên dịch như c++... Sẽ dùng máy ảo. File Python sẽ chuyển thành bytecode đưa qua thông dịch và cho ra kết quả. Thì c++ sẽ là phải build xong toàn bộ chương trình xong rồi mới chạy được. Còn Python thì có thể chạy từng dòng được. REPL là read eval print loop có thể chạy ở terminal, thường dùng để test các lệnh đơn giản. Còn script mode thì viết file .py và chạy python ... ở terminal thì dùng ở các chương trình lớn, chia service và module ...

2. Virtual environment là gì và tại sao mỗi project nên có môi trường riêng?
Môi trường ảo .venv để cài các thư viện ... Mỗi project cần môi trường riêng để tránh xung đột thư viện.

3. Python dynamic typing nghĩa là gì?
Python không cần khai báo type như c++, có thể chuyển type linh hoạt

4. Sự khác nhau giữa int, float, str, bool và None là gì?
int là số nguyên, float số thực, str string, bool true false, None là không xác định

5. Vì sao int("3.5") gây lỗi nhưng int(3.5) không gây lỗi?
TypeError, không thể ép str về int.

6. Tại sao 10 / 2 trả về 5.0, còn 10 // 2 trả về 5?
Tôi nghĩ phép chia trong python mặc định là float như input mặc định là str. còn // là floor về số nguyên.

7. Tại sao input() cần được kết hợp với int() hoặc float() khi tính toán?
Vì input() mặc định cho ra str

8. Tại sao bool("False") trả về True?
Vì đây là ép kiểu, chỉ cần str không rỗng thì sẽ là True, "False" ở đây là str. Nếu là bool(False) thì sẽ là False

9. Sự khác nhau giữa toán tử = và == là gì?
= là gán, == là so sánh

10. Syntax error, runtime error và logic error khác nhau như thế nào?
syntax là lỗi cú pháp khi thông dịch, runtime là lỗi trong khi chạy, có thể liên quan đến dependency ..., logic error là cho ra kết quả nhưng kết quả sai.
