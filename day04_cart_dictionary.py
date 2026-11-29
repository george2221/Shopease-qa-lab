def quantity_error(quantity):
    if type(quantity) is not int:
        return "Quantity must be an integer"
    if quantity < 1:
        return "Invalid quantity"
    return None

keyboard = {
    "name": "Keyboard",
    "unit_price": 899,
    "quantity": 2,
}
mouse={
    "name": "Mouse",
    "unit_price":499,
    "quantity":3,
}
usb_cable={"name":"USB-Cable","unit_price":199,}
mouse["quantity"] = "0"

cart_items = [keyboard, mouse,usb_cable,]
cart_total=0
for item in cart_items:
    if "quantity" not in item:
         print("Missing quantity for:", item["name"])
         continue
    quantity = item["quantity"]
    error = quantity_error(quantity)
    if error is not None:
        print(error, "for:", item["name"])
        continue
    subtotal = item["unit_price"] * item["quantity"]
    print(item["name"], subtotal)
    cart_total += subtotal
print("Total of processed items:", cart_total)

validation_cases = [
    ("0", "Quantity must be an integer"),
    (0, "Invalid quantity"),
    (1, None),
]

for test_quantity, expected_error in validation_cases:
    actual_error = quantity_error(test_quantity)
    if actual_error == expected_error:
        print("PASS | Quantity:", repr(test_quantity))
    else:
        print("FAIL | Quantity:", repr(test_quantity),
              "| Expected:", expected_error, "| Actual:", actual_error)