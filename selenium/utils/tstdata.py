# Positive Log In Testing
valid_user = {"username": "standard_user", "password": "secret_sauce"}

# Negative Log In Testing
invalid_users = [
    {"username": "locked_out_user", "password": "secret_sauce"},
    {"username": "standard_user", "password": "wrong_pass"},
    {"username": "", "password": "secret_sauce"},
    {"username": "standard_user", "password": ""},
]

cart_test_data = {
    "items": ["Sauce Labs Backpack", "Sauce Labs Bike Light"],
    "customer": {"first": "John", "last": "Doe", "postal": "12345"}
}