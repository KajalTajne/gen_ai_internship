import numpy as numpy
import pandas as pd

#a) Read the CSV
product=pd.read_csv(r"C:\Users\A\OneDrive\Desktop\Gen_ai_internship\IIT-Jun-09-2026-GenAI\Assignment\products.csv")
print(product)

#b) Print each row in a clean format


#c) Total number of rows
print("Total number of rows:",len(product))

#d) Total number of products priced above 500
count=len(product[product["price"]>500])
print("Total number of produvts prices abive 500 are:",count)

#e) Average price of all products
avg=product["price"].mean()
print("Average price of teh product is:",avg)

#List all products belonging to a specific category (user inp
print(product[product["category"]=="Electronics"])

print(product[product["category"]=="Accessories"])

print(product[product["category"]=="Stationery"])

#Total quantity of all items in stock
print("Total quantity of all items in stock:",product["quantity"].sum())