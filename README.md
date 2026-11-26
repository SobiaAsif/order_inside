# Order Insights Assignment

## Dashboard Screenshots

C:\Users\DELL\Downloads\order_insights_assignment\pictures\dashboard.PNG

C:\Users\DELL\Downloads\order_insights_assignment\pictures\dashboard1.PNG

Cleans `data/orders_raw.csv`, explores it, draws charts and shows a Streamlit dashboard.

## Setup
```
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run
```
python cleaning.py      # creates data/orders_clean.csv and output/data_quality_report.csv
python explore.py       # prints statistics, saves 3 charts in output/
python -m streamlit run app.py
```

## Data issues found
1. Inconsistent `region`/`category` text (extra spaces, mixed case like `south `, `home`).
2. Invalid values: `unknown` in unit_price, `not_available` in order_date, negative order_value.
3. Missing values (quantity, delivery_days, status) and 3 duplicate rows.
