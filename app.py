def calculate_bill(price,quantity):
    total = price * quantity
    return total

def check_customer(age):
    if age >= 18:
        return "Eligible"
    else:
        return "Not Eligible"