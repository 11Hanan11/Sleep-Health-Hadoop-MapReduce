# Sleep Health and Lifestyle Analysis Using Hadoop MapReduce

## Project Overview

This project analyses sleep health and lifestyle data using Hadoop MapReduce and Python. A selected subset of 200 records was processed to compare sleep patterns and stress levels across 10 occupations.

## Project Objectives

- Count the number of people in each occupation.
- Calculate the average sleep duration.
- Calculate the average sleep quality.
- Calculate the average stress level.

## Tools and Technologies

- Apache Hadoop
- HDFS
- Python
- Hadoop Streaming
- Cloudera QuickStart
- Microsoft Power BI

## Project Files

- `mapper.py`: Extracts the required information from the dataset.
- `reducer.py`: Calculates the count and average values for each occupation.
- `driver.sh`: Contains the Hadoop Streaming command used to execute the MapReduce job.

## Execution

The dataset is uploaded to HDFS before running the MapReduce job. The Mapper and Reducer process the records, and the final results are stored in the HDFS output directory.

## Results

The project successfully processed 200 records across 10 occupations. The results were visualized using Microsoft Power BI to compare sleep duration, sleep quality, stress levels, and the number of people in each occupation.
