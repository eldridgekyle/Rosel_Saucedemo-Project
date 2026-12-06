# Oral defense outline

1. Introduce the goal: use browser automation to check SauceDemo's login and shopping flow.
2. Explain config/config.py: it keeps the sample URL, users, password, and wait timeout together.
3. Explain the page classes: each class keeps a page's locators and simple browser actions together.
4. Explain pytest: each test starts with a clear setup, performs a few actions, and checks a result with assert.
5. Explain parameterization: one readable test can check several accounts, fields, products, or sort choices as separate cases.
6. Explain explicit waits: Selenium waits for an element to be visible or clickable instead of guessing how long a page needs.
7. Explain failure screenshots and the HTML report: they help show what happened when a test fails.
8. Demonstrate one login test and one order test, then show the subtotal, tax, and total checks.
