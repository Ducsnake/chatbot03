
DROP TABLE IF EXISTS Student;
DROP TABLE IF EXISTS Course;

CREATE TABLE Student (
    Student_id INT PRIMARY KEY,
    student_name VARCHAR(50),
    class VARCHAR(50),
    course_id INT
);

INSERT INTO Student (Student_id, student_name, class, course_id)
VALUES 
(1, 'Van A', 'May tinh', 12),
(2, 'Van B', 'Kinh te', 34),
(3, 'Van C', 'Toan Tin', 56); 

-- Tạo bảng Course
CREATE TABLE Course (
    Course_id INT PRIMARY KEY,
    course_name VARCHAR(50)
);

INSERT INTO Course (Course_id, course_name)
VALUES 
(12, 'Giai tich'),
(34, 'Thong ke'),
(56, 'Toan Tin'); 

SELECT * FROM Student;
SELECT * FROM Course;

---Sử dụng tích Descartes 
SELECT * FROM Student, Course;

---Sử dụng join
SELECT *
FROM Student, Course
WHERE Student.course_id = Course.Course_id;

SELECT *
FROM Student 
JOIN Course ON Student.course_id = Course.Course_id;


SELECT MAX(course_id) FROM Student; ---GTLN
SELECT MIN(course_id) FROM Student; ---GTNN
SELECT SUM(course_id) FROM Student; ---TÍNH TỔNG
SELECT AVG(course_id) FROM Student; ---GTTB
SELECT COUNT(course_id) FROM Student; ---TÍNH SỐ ĐẾM BẢN GHI
SELECT COUNT (*) FROM Student;

SELECT class, COUNT(Student_id) AS student_count
FROM Student
GROUP BY class
HAVING SUM(course_id) > 40;

CREATE TABLE students (
    student_id INT PRIMARY KEY, 
    name VARCHAR(50), 
    class VARCHAR(50), 
    score FLOAT
);
INSERT INTO students (student_id, name, class, score) VALUES
(21, 'Van A', 'May Tinh', 6.7),
(12, 'Van B', 'Kinh Te', 7.5),
(32, 'Van C', 'Toan Tin', 7.9),
(14, 'Duc A', 'Kinh Te', 8.8),
(51, 'Dao C', 'May Tinh', 8.1),
(16, 'Van T', 'Toan Tin', 6.8);

SELECT * FROM students

SELECT class, 
       AVG(score) AS avg_score,
       CASE 
           WHEN AVG(score) >= 9.0 THEN 'Xuất sắc'
           WHEN AVG(score) >= 8.0 THEN 'Khá'
           ELSE 'Trung bình'
       END
FROM students
GROUP BY class
HAVING AVG(score) < 8.0


SELECT COUNT(Student_id) FROM Students ---TÍNH SỐ ĐẾM BẢN GHI
GROUP BY class
HAVING AVG(score) >8.5;

Select AVG(score) from students
SELECT *,
    CASE 
        WHEN course_id = 9 THEN 'Xuất sắc'
        WHEN course_id = 34 THEN 'Kinh tế'
        WHEN course_id = 56 THEN 'Toán học'
        ELSE 'Khác'
    END AS Course_Category
FROM Student;





SELECT Student_id, student_name, course_id,
    CASE 
        WHEN course_id = 12 THEN 'Khoa học tự nhiên'
        WHEN course_id = 34 THEN 'Kinh tế'
        WHEN course_id = 56 THEN 'Toán học'
        ELSE 'Khác'
    END AS Course_Category
FROM Student;


SELECT * FROM Student
WHERE 
    CASE 
        WHEN course_id = 12 THEN 1
        ELSE 0
    END = 1;

---ROW_NUMBER() – Đánh số thứ tự không trùng: Gán số thứ tự duy nhất cho mỗi hàng trong một tập hợp kết quả, dựa trên thứ tự sắp xếp.
SELECT *, 
    ROW_NUMBER() OVER (PARTITION BY class ORDER BY student_name) AS row_num
FROM Student;


---RANK() – Xếp hạng có khoảng trống: Gán thứ hạng cho mỗi hàng, các giá trị bằng nhau sẽ có cùng một hạng, nhưng hạng tiếp theo sẽ bị bỏ qua.
SELECT *, 
    RANK() OVER (ORDER BY course_id ASC) AS ranking
FROM Student;

---DENSE_RANK() – Xếp hạng không bỏ khoảng trống: Giống RANK(), nhưng không bỏ qua hạng khi có giá trị bằng nhau.
SELECT *, 
    DENSE_RANK() OVER (ORDER BY course_id ASC) AS dense_ranking
FROM Student;

---NTILE(n) – Chia nhóm dữ liệu: Chia dữ liệu thành n nhóm có kích thước gần bằng nhau.
SELECT *, 
    NTILE(2) OVER (ORDER BY course_id) AS group_num
FROM Student;

---AGGREGATE WINDOW FUNCTIONS – Hàm gộp trên cửa sổ dữ liệu: Có thể sử dụng SUM(), AVG(), COUNT(), MIN(), MAX() như Window Functions để thực hiện phép tính mà không làm mất các hàng gốc.
SELECT *, 
    COUNT(*) OVER (PARTITION BY class) AS total_students
FROM Student;

---Thiết lập giá trị trường DATETIME
CREATE TABLE Orders (
    order_id INT PRIMARY KEY,
    customer_name VARCHAR(50),
    order_date DATETIME
);

---Chèn data vào bảng
INSERT INTO Orders (order_id, customer_name, order_date)
VALUES (1, 'Nguyen Van A', '2024-02-25 10:30:00'),
       (2, 'Tran Thi B', '2024-02-26 15:45:00');

SELECT * FROM Orders;

---EXTRACT và DATE_PART: Dùng để lấy một phần của giá trị thời gian (YEAR, MONTH, DAY, HOUR, MINUTE, SECOND).
SELECT order_id, 
       EXTRACT(YEAR FROM order_date) AS order_year,
       EXTRACT(MONTH FROM order_date) AS order_month,
       EXTRACT(DAY FROM order_date) AS order_day
FROM Orders;

---SELECT order_id, 
       ---DATE_PART('year', order_date) AS order_year,
       ---DATE_PART('month', order_date) AS order_month,
       ---DATE_PART('day', order_date) AS order_day
---FROM Orders;


---DATE_ADD và DATE_SUB: Dùng để cộng/trừ khoảng thời gian vào một giá trị DATETIME hoặc DATE
SELECT order_id, order_date, 
       DATE_ADD(order_date, INTERVAL 7 DAY) AS new_date
FROM Orders;

SELECT order_id, order_date, 
       DATE_SUB(order_date, INTERVAL 3 HOUR) AS new_date
FROM Orders;



---DATEDIFF và TIMESTAMPDIFF
---DATEDIFF – Tính số ngày giữa hai mốc thời gian:
SELECT order_id, 
       DATEDIFF(NOW(), order_date) AS days_since_order
FROM Orders;
---TIMESTAMPDIFF – Linh hoạt hơn, cho phép tính theo năm, tháng, ngày, giờ, phút, giây:
SELECT order_id, 
       TIMESTAMPDIFF(HOUR, order_date, NOW()) AS hours_since_order
FROM Orders;

---TỐI ƯU HÓA TRUY VẤN VỚI INDEX VÀ CONSTRAINT
---Tạo INDEX để tăng tốc truy vấn:
CREATE INDEX idx_order_date ON Orders(order_date);
---Kiểm tra Kiểm tra kế hoạch truy vấn bằng EXPLAIN:
EXPLAIN SELECT * FROM Orders WHERE order_date > '2024-02-25';


---CONSTRAINT
--- Ràng buộc UNIQUE
ALTER TABLE Orders ADD CONSTRAINT unique_customer UNIQUE (customer_name);
---Ràng buộc CHECK (chỉ trong PostgreSQL, SQL Server):
ALTER TABLE Orders ADD CONSTRAINT check_order_date CHECK (order_date >= '2024-01-01');
---Ràng buộc FOREIGN KEY (khi liên kết với bảng khác):
ALTER TABLE Orders ADD CONSTRAINT fk_customer FOREIGN KEY (customer_id) REFERENCES Customers(customer_id);


---UNION
---UNION kết hợp dữ liệu từ nhiều truy vấn nhưng chỉ lấy kết quả không trùng lặp. Nếu muốn giữ dữ liệu trùng, dùng UNION ALL.
---Ví dụ: Kết hợp danh sách đơn hàng từ hai bảng khác nhau:
SELECT order_id, customer_name, order_date FROM Orders
UNION
SELECT order_id, customer_name, order_date FROM Old_Orders;

---Dùng UNION ALL để giữ trùng lặp:
SELECT order_id, customer_name, order_date FROM Orders
UNION ALL
SELECT order_id, customer_name, order_date FROM Old_Orders;




SELECT CAST ('2025-01-01 14:30:00' AS DATETIME) AS converted_datetime; ---3: 2025-01-01 14:30:00.000
---Giải thích: Chuỗi này đúng chuẩn định dạng YYYY-MM-DD HH:MI:SS nên SQL hiểu và chuyển đúng sang kiểu DATETIME với cả phần ngày và giờ.

SELECT CAST ('2025-01-01' AS DATETIME) AS converted_datetime; ---2: 2025-01-01 00:00:00.000
---Giải thích: Chuỗi chỉ có phần ngày (YYYY-MM-DD), không có giờ nên SQL mặc định thêm 00:00:00 ở phần giờ.

SELECT CAST ('01-01-2025' AS DATE) AS converted_datetime; ---2025-01-01
---Vì chuỗi '01-01-2025' khi CAST sang DATE nếu SQL hiểu là định dạng DD-MM-YYYY thì sẽ thành 2025-01-01



SELECT STR_TO_DATE('2025-01-01', '%Y-%m-%d') AS converted_datetime;
SELECT STR_TO_DATE('2025-01-01', '%Y-%M-%d') AS converted_datetime;
SELECT STR_TO_DATE('2025-01-01 13:00', '%Y-%m-%d %H:%i') AS converted_datetime;










