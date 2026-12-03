headers = ["Item", "Category", "Quantity"]
rows = [
    ["Notebook", "Stationery", 5],
    ["Coffee Beans", "Pantry", 2],
    ["USB Cable", "Electronics", 3],
]

print(f"{headers[0]:<15} {headers[1]:<15} {headers[2]:>8}")
print("-" * 40)
for item, category, qty in rows:
    print(f"{item:<15} {category:<15} {qty:>8}")