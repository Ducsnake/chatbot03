-- Tạo bảng StudentScore
CREATE DATABASE StudentDB;
USE StudentDB;
CREATE TABLE StudentScores (
    student_id INT,
    student_name VARCHAR(50),
    score DECIMAL(3,1),
    exam_date DATE,
    subjects_enrolled INT
);

INSERT INTO StudentScores (student_id, student_name, score, exam_date, subjects_enrolled) VALUES
(1, 'Nguyen Van A', 8.5, '2024-01-15', 3),
(2, 'Tran Thi B', 9, '2024-01-15', 1),
(3, 'Le Van C', 7, '2024-01-15', 2),
(4, 'Pham Thi D', 8, '2024-01-16', 5),
(5, 'Hoang Van E', 7.5, '2024-01-16', 4),
(6, 'Dang Thi F', 6.5, '2024-01-16', 2),
(7, 'Vo Van G', 9.5, '2024-01-17', 1),
(8, 'Bui Thi H', 8, '2024-01-17', 3),
(9, 'Do Van I', 7.5, '2024-01-17', 3),
(10, 'Hoang Bach K', 7.2, '2024-01-16', 5);
-- Tính điểm trung bình
SELECT AVG(score) AS average_score FROM StudentScores;

-- Tính điểm trung bình bằng cách sử dụng tổng và đếm
SELECT Sum(score)/(count(score) * 1.0) as average_score
from StudentScores



-- Tính điểm trung bình sau khi loại bỏ điểm cao nhất và thấp nhất
WITH ScoreLimits AS (
    SELECT MAX(score) AS score_max, MIN(score) AS score_min FROM StudentScores)
SELECT AVG(score)
FROM StudentScores, ScoreLimits
WHERE score < score_max AND score > score_min;


-- Tính trung bình sau khi loại bỏ điểm cao nhất và thấp nhất (Cách khác)
SELECT AVG(score)
FROM StudentScores,
    (SELECT MAX(score) AS score_max FROM StudentScores) AS T1,
    (SELECT MIN(score) AS score_min FROM StudentScores) AS T2
WHERE score < T1.score_max AND score > T2.score_min;


-- Tính số lượng môn học trung bình mà sinh viên đăng ký dựa trên tần số
WITH Histogram(subjects_enrolled, Frequency) AS (
    SELECT subjects_enrolled, COUNT(*)
    FROM StudentScores
    GROUP BY subjects_enrolled
)
SELECT (1.0 * SUM(subjects_enrolled * Frequency)) / SUM(Frequency) AS avg_subjects
FROM Histogram;

-- Tính số lượng môn học trung bình dựa trên xác suất
WITH NHistogram(subjects_enrolled, Prob) AS (
    SELECT subjects_enrolled, SUM(1.0 / total)
    FROM StudentScores, (SELECT COUNT(*) AS total FROM StudentScores) AS Temp
    GROUP BY subjects_enrolled
)
SELECT SUM(subjects_enrolled * Prob) AS avg_subjects
FROM NHistogram;


-- PHÂN TÍCH ĐƠN BIẾN
-- Xđ khoảng GTNN; GTLN
SELECT MIN(score) AS min_score FROM StudentScores;
SELECT MAX(score) AS max_score FROM StudentScores;
-- Tính độ lệch chuẩn của Score
SELECT 
    SQRT(SUM(POWER(score - (SELECT AVG(score) FROM StudentScores), 2)) / (COUNT(score) - 1)) AS std_dev
FROM StudentScores;
-- Khi dùng hàm có sẵn:
SELECT STDDEV_SAMP(score) AS std_dev FROM StudentScores; -- n-1 mẫu
SELECT STD(score) AS std_dev FROM StudentScores; -- n tổng thể

-- Tính phương sai của Score
SELECT 
    SUM(POWER(score - (SELECT AVG(score) FROM StudentScores), 2)) / (COUNT(score) - 1) AS variance 
FROM StudentScores;
-- Khi dùng hàm có sẵn:
SELECT VAR_SAMP(score) AS variance FROM StudentScores; -- n - 1 mẫu
SELECT variance(score) AS variance FROM StudentScores;  -- n tổng thể

-- Với các thuộc tính kiểu số 
-- skewness (Độ nghiêng/ chệch) và kurtosis (Mức độ tập trung gtri xa tbinh)

-- Dữ liệu phân loại

-- Tính hiệp phương sai của cột điểm
SELECT 
    SUM((score - (SELECT AVG(score) FROM StudentScores)) * 
        (subjects_enrolled - (SELECT AVG(subjects_enrolled) FROM StudentScores))) 
    / COUNT(*) AS covariance
FROM StudentScores;

-- Hệ số tương quan pearson
CREATE DATABASE DataDB;
USE DataDB;
CREATE TABLE Data (
    ID INT PRIMARY KEY,
    Num1 FLOAT,
    Num2 FLOAT
);

INSERT INTO Data (ID, Num1, Num2) VALUES
(1, 3.5, 7.2),
(2, 5.1, 8.4),
(3, 7.8, 6.9),
(4, 9.0, 10.2),
(5, 11.3, 4.5),
(6, 13.7, 12.8);

SELECT * FROM Data;
-- Tính hệ số rank theo 2 phương pháp
-- Phương pháp 1: Kendall’s τ  (Xem lại )
WITH Pairs AS (
    SELECT 
        A.ID AS ID_A, B.ID AS ID_B, 
        A.Num1 AS Num1_A, B.Num1 AS Num1_B, 
        A.Num2 AS Num2_A, B.Num2 AS Num2_B,
        SIGN(A.Num1 - B.Num1) * SIGN(A.Num2 - B.Num2) AS Concordance
    FROM Data A
    JOIN Data B ON A.ID < B.ID
)
SELECT 
    (SUM(CASE WHEN Concordance = 1 THEN 1 ELSE 0 END) - 
     SUM(CASE WHEN Concordance = -1 THEN 1 ELSE 0 END)) / 
    (COUNT(*) * (COUNT(*) - 1) / 2) AS Kendall_Tau
FROM Pairs;




-- Phương pháp 2: Spearman’s ρ
WITH RankedData AS (
    SELECT 
        ID, 
        Num1, 
        Num2,
        RANK() OVER (ORDER BY Num1) AS Rank_Num1,
        RANK() OVER (ORDER BY Num2) AS Rank_Num2
    FROM Data
)

SELECT 
    1 - (6 * SUM(POWER(CAST(Rank_Num1 AS SIGNED) - CAST(Rank_Num2 AS SIGNED), 2))) / 
        (COUNT(*) * (POWER(COUNT(*), 2) - 1)) AS Spearman_Correlation
FROM RankedData;


SELECT 
    SUM((Num1 - (SELECT AVG(Num1) FROM Data )) * 
        (Num2 - (SELECT AVG(Num2) FROM Data))) 
    /( COUNT(*) - 1) AS covariance
FROM Data;


