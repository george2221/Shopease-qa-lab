def is_quantity_valid(quantity1):
    return quantity1 >= 1

keyboard_quantities=[-1,0,1,2,3]
for quantity2 in keyboard_quantities :
    is_valid=is_quantity_valid(quantity2)
    print("Keyboard quantity:", quantity2)
    print("Is it valid?", is_valid)


test_cases = [
    (-1, False),
    (1, True),(0,False),(2,True),(3,True),
]

pass_count = 0
fail_count = 0
for quantity3, expected_valid in test_cases:
    actual_valid = is_quantity_valid(quantity3)

    if actual_valid == expected_valid:
        pass_count += 1
        print("PASS | Quantity:", quantity3)
    else:
        fail_count += 1
        print("FAIL | Quantity:", quantity3,
              "| Expected:", expected_valid, "| Actual:", actual_valid)

print("Passed:", pass_count, "| Failed:", fail_count)