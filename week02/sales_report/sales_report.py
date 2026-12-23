import csv
from pathlib import Path

folder = Path(__file__).parent 
path = folder / "sales.csv"

def sales_report():
    with open(path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        total_revenue = 0
        for row in reader:
            revenue = int(row["quantity"]) * float(row["price"])  
            total_revenue += revenue
            print(row["name"] + " = " + str(revenue))
        print("Total = " + str(total_revenue))

sales_report()

# Quantity converted to int because quantity is not float number.
# Price converted to float because of price can be 2.5.