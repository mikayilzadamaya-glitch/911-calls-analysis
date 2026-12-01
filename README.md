# 911 Calls Analysis

Exploratory data analysis (EDA) of emergency 911 call records, completed as a capstone project during my data analytics course.

## Questions answered
- Which zip codes and townships generate the most 911 calls?
- What are the main reasons for calls (EMS, Fire, Traffic)?
- How does call volume change by hour, day of week and month?

## Dataset
Kaggle "Emergency - 911 Calls" dataset (`911.csv`). Download it and place it in the `data/` folder.
Columns used: `title`, `timeStamp`, `zip`, `twp`.

## Steps
1. Loaded and inspected the data (`info`, `head`)
2. Ranked top zip codes and townships with `value_counts`
3. Extracted the call **reason** from the `title` column
4. Created `hour`, `month` and `day_of_week` features from the timestamp
5. Visualized patterns with count plots and heatmaps (day vs hour, day vs month)

## Key findings
<!-- Add 3-4 bullet points with your own findings after running the analysis, e.g. busiest hours, most common reason. -->

## Tools
Python, pandas, seaborn, matplotlib

## How to run
```bash
pip install -r requirements.txt
python 911_calls_analysis.py
```
