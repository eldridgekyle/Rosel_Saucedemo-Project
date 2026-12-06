# Automated test case coverage

The six pytest files define 78 collected cases. Parameterized examples are separate cases when pytest collects them.

| Test file | Cases | Main coverage |
| --- | ---: | --- |
| test_login.py | 17 | Five available accounts, locked account, incorrect passwords, empty login fields, and login control visibility |
| test_inventory.py | 24 | Inventory controls, six products, four sort choices, add/remove for every product, images, browser back, and refresh |
| test_cart.py | 16 | Empty cart, each product appearing and being removed, two-item count, continue shopping, and checkout navigation |
| test_checkout.py | 10 | Valid information, each required field empty, all fields empty, one-character boundaries, and form control visibility |
| test_order.py | 8 | Order confirmation, subtotal, 8% tax, final total for one and two products, and checkout cancellation |
| test_logout.py | 3 | Logout link, return to login, and direct inventory access after logout |
| **Total** | **78** | |

## Account coverage

- standard_user: successful login and the normal shopping workflows.
- locked_out_user: login is refused with the locked account message.
- problem_user: successful login is checked.
- performance_glitch_user: successful login is checked with explicit waits.
- error_user: successful login is checked.
- visual_user: successful login is checked.

All six accounts use secret_sauce. Additional negative login cases try an incorrect password for each available account.
