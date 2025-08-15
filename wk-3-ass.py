def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        final_price = price - (price * discount_percent / 100)
        return final_price
    else:
        return price

price = float(input("Enter the original price: "))
discount_percent = float(input("Enter the discount percentage: "))

final_price = calculate_discount(price, discount_percent)
if discount_percent >= 20:
    print(f"Final price after {discount_percent}% discount is: {final_price}")

else:
    print(f"No discount applied. Price remains: {final_price}")    