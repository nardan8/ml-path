import csv
from pathlib import Path

folder = Path(__file__).parent 
path = folder / "sales.csv"

def sales_report():
    """Reads sales reports from file and prints them with total in the end."""
    with open(path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        total_revenue = 0
        best_seller_revenue = 0
        best_seller_name = ""
        for row in reader:
            revenue = int(row["quantity"]) * float(row["price"])  
            total_revenue += revenue
            if best_seller_revenue < revenue:
                best_seller_revenue = revenue
                best_seller_name = row["name"]
            print(row["name"] + " = " + f"{revenue:.2f}")
        print("Total = " + f"{total_revenue:.2f}")
        print("Best seller: " + best_seller_name + " = " + f"{best_seller_revenue:.2f}")

sales_report()

# Quantity converted to int because quantity is not float number.
# Price converted to float because of price can be 2.5.