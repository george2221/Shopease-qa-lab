product_name1= "Wireless Mouse"
product_name2 = "Keyboard"
unit_price1 = 499
unit_price2 =899
quantity1 = 0
quantity2 =2
print("Are both quantities valid?", quantity1 >= 1 and quantity2 >= 1)
total_price1 = unit_price1 * quantity1
total_price2 = unit_price2 * quantity2
cart_total = total_price1 + total_price2
print(product_name1, total_price1)
print(product_name2, total_price2)
print("Cart total:", cart_total)
expected_total = 3295
print("Does the total match?", cart_total == expected_total)
if quantity1 < 1 or quantity2 < 1:
    print("Invalid quantity")
elif cart_total == expected_total:
    print("pass")
else:
    print("fail |expected_total :", expected_total , "|cart total :",cart_total )