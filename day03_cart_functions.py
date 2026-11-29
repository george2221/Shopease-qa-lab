def calculate_subtotal(unit_price, quantity=1):
    subtotal = unit_price * quantity
    return subtotal
def is_quantity_valid(quantity1):
    return quantity1 >= 1
mouse_subtotal = calculate_subtotal(unit_price=499,quantity= 3)
keyboard_subtotal = calculate_subtotal(unit_price=899, quantity=2)
print(mouse_subtotal,keyboard_subtotal)
cart_total = mouse_subtotal + keyboard_subtotal
print("Cart total:", cart_total)
print("Default quantity:", calculate_subtotal(899))
print("Explicit quantity:", calculate_subtotal(899,0))
keyboard_quantity = 2

if is_quantity_valid(keyboard_quantity):
    print("Keyboard subtotal:", calculate_subtotal(899, keyboard_quantity))
else:
    print("Invalid keyboard quantity")

print(mouse_subtotal)