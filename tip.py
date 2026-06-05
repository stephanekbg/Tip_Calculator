def main():
    

    # get user's bill amount 
    bill_amount = proper_bill(input("What's the bill?: "))

    # get user's tip percentage
    percentage = proper_percentage(input("What's the tip percentge?: "))
    
    display_total_amount(bill_amount , percentage)

    # we need functions to clean the input then convert them properly
    
def proper_bill(b):
    # replacing the $ with ""
    b = b.replace("$", "")
    # then converting it to float
    b = float(b)
    # print(type(b))
    return b

def proper_percentage(p):
    # replacing % with ""
    p = p.replace("%", "")
    # converting to float
    p = float(p)
    p /= 100
    # print(type(p)) checking
    # print(p) checking
    return p

def display_total_amount(amount , tip):
    tip *= amount
    
    total = tip + amount
    
    print(f"""
          --- Tip Calculator ---
          Tip : {tip}$
          Total Bil Amount = {total}$
          """)
    
main()