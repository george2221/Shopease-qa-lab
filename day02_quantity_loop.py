keyboard_quantities=[-1,0,1,2,3]
for quantity in keyboard_quantities :
    is_valid=quantity>=1
    print("Keyboard quantity:", quantity)
    print("Is it valid?", is_valid)


test_cases = [
    (-1, False),
    (1, True),(0,False),(2,True),(3,True),
]

pass_count = 0
fail_count = 0
for quantity, expected_valid in test_cases:
    actual_valid = quantity >= 1

    if actual_valid == expected_valid:
        pass_count += 1
        print("PASS | Quantity:", quantity)
    else:
        fail_count += 1
        print("FAIL | Quantity:", quantity,
              "| Expected:", expected_valid, "| Actual:", actual_valid)

print("Passed:", pass_count, "| Failed:", fail_count)