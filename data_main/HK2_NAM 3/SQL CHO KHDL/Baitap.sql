DROP TABLE IF EXISTS Students;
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


SELECT class,
    MAX(score)
FROM students
GROUP BY class;



SELECT student_id, name, class, score,
       ROW_NUMBER() OVER (PARTITION BY class ORDER BY score DESC) AS rank
FROM students;


SELECT student_id, name, class, score,
       AVG(score) OVER (PARTITION BY class ORDER BY score) AS avg_student
FROM students;







SELECT CAST ('2025-01-01 14:30:00' AS DATETIME) AS converted_datetime; ---3: 2025-01-01 14:30:00.000
---Giải thích: Chuỗi này đúng chuẩn định dạng YYYY-MM-DD HH:MI:SS nên SQL hiểu và chuyển đúng sang kiểu DATETIME với cả phần ngày và giờ.

SELECT CAST ('2025-01-01' AS DATETIME) AS converted_datetime; ---2: 2025-01-01 00:00:00.000
---Giải thích: Chuỗi chỉ có phần ngày (YYYY-MM-DD), không có giờ nên SQL mặc định thêm 00:00:00 ở phần giờ.

SELECT CAST ('01-01-2025' AS DATE) AS converted_datetime; ---2025-01-01
---Vì chuỗi '01-01-2025' khi CAST sang DATE nếu SQL hiểu là định dạng DD-MM-YYYY thì sẽ thành 2025-01-01






select getdate(),
extract(day from getdate()) as a_day,
extract(month from getdate()) as a_month,
extract(year from getdate()) as a_year;