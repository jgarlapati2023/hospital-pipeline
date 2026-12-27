-- 1. Top 5 states by average rating (at least 20 rated hospitals)
SELECT state,
       COUNT(hospital_overall_rating) AS rated_hospitals,
       ROUND(AVG(hospital_overall_rating)::numeric, 2) AS avg_rating
FROM hospitals
GROUP BY state
HAVING COUNT(hospital_overall_rating) >= 20
ORDER BY avg_rating DESC
LIMIT 5;

-- 2. Number of hospitals by type
SELECT hospital_type, COUNT(*) AS total
FROM hospitals
GROUP BY hospital_type
ORDER BY total DESC;

-- 3. Average rating by ownership
SELECT hospital_ownership,
       COUNT(hospital_overall_rating) AS rated_hospitals,
       ROUND(AVG(hospital_overall_rating)::numeric, 2) AS avg_rating
FROM hospitals
GROUP BY hospital_ownership
HAVING COUNT(hospital_overall_rating) >= 20
ORDER BY avg_rating DESC;