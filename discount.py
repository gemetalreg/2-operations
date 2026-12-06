good_price = float(input("Enter good price: "))
discount_perc = float(input("Enter discount in percent: "))

price_with_discount = good_price * (100 - discount_perc) / 100

print(f"{price_with_discount=}")
