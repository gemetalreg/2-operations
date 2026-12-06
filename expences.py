food_price = float(input("Enter food price: "))
transport_price = float(input("Enter transport price: "))
entertainment_price = float(input("Enter entertainment price: "))

total_price = food_price + transport_price + entertainment_price
avg_price = total_price / 3

print(f"{total_price=}")
print(f"{avg_price=}")
