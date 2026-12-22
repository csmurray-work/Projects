-- Include anyone whose last observed day equals the landmark.
SELECT l.arm, l.day, COUNT(p.time) AS sql_risk
FROM landmarks AS l
LEFT JOIN patients AS p ON p.trt = l.arm AND p.time >= l.day
GROUP BY l.arm, l.day
ORDER BY l.arm, l.day;
