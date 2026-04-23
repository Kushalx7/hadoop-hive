CREATE DATABASE IF NOT EXISTS crime_dw;
USE crime_dw;

CREATE EXTERNAL TABLE IF NOT EXISTS crime_by_area (
  area_name STRING,
  total_count INT
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY '\t'
STORED AS TEXTFILE
LOCATION '/output/crime_by_area';

SELECT * FROM crime_by_area LIMIT 10;

SELECT area_name, total_count
FROM crime_by_area
ORDER BY total_count DESC
LIMIT 10;

SELECT area_name, total_count
FROM crime_by_area
ORDER BY total_count ASC
LIMIT 10;

SELECT SUM(total_count) AS total_records
FROM crime_by_area;
