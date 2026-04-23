# Crime Data Analysis using Hadoop, Python MapReduce, and Hive

## Objective
To process and analyze crime data using Hadoop HDFS, Python MapReduce via Hadoop Streaming, and Hive on Ubuntu.

## Tools Used
- Ubuntu (Oracle VM)
- Hadoop (HDFS, YARN)
- Python
- Hadoop Streaming
- Hive

## Dataset
Crime_Data_from_2020_to_2024.csv

## Workflow
1. Uploaded raw CSV dataset to HDFS
2. Processed the dataset using Python MapReduce
3. Generated aggregated output by AREA NAME
4. Stored output in HDFS
5. Created an external Hive table on the MapReduce output
6. Queried the results using Hive SQL

## MapReduce Logic
- Mapper emits: `(area_name, 1)`
- Reducer sums counts for each area

## Hive Output Example
Top crime areas included:
- Central — 69668
- 77th Street — 61755
- Pacific — 59513
- Southwest — 57434
- Hollywood — 52429

## Conclusion
This project demonstrates a complete Hadoop-based analytics pipeline, from distributed storage in HDFS to batch processing with MapReduce and warehouse-style querying with Hive.
