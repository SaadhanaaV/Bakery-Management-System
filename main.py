"""
main.py — Console UI for Bakery Management System
Replace/extend this with your original project code if you already built it.
"""
from tabulate import tabulate
import getpass
import json
import os
import db

def ensure_db():
    # If user hasn't created schema yet, offer to init
    try:
        db.init_db()
    except Exception as e:
        # likely due to permissions; ignore quietly
        pass

def print_items(rows):
    print(tabulate(rows, headers=["ID", "Name", "Price", "Stock"], tablefmt="github"))

def menu():
    print("\n=== Bakery Management ===")
    print("1) List items")
    print("2) Add item")
    print("3) Add stock")
    print("4) Record sale")
    print("5) Daily summary")
    print("0) Exit")

def main():
    ensure_db()
    while True:
        menu()
        choice = input("Choose: ").strip()
        if choice == "1":
            rows = db.list_items()
            print_items(rows)
        elif choice == "2":
            name = input("Item name: ")
            price = float(input("Price: "))
            stock = int(input("Initial stock: "))
            db.add_item(name, price, stock)
            print("Item added.")
        elif choice == "3":
            item_id = int(input("Item ID: "))
            delta = int(input("Add how many? (negative to reduce): "))
            db.update_stock(item_id, delta)
            print("Stock updated.")
        elif choice == "4":
            item_id = int(input("Item ID: "))
            qty = int(input("Quantity sold: "))
            try:
                db.record_sale(item_id, qty)
                print("Sale recorded.")
            except Exception as e:
                print("Error:", e)
        elif choice == "5":
            rows = db.daily_summary()
            print(tabulate(rows, headers=["Day", "Sales", "Total Qty", "Revenue"], tablefmt="github"))
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
