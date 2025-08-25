def calculate_discount(price,discount_percent):
    discount_percent=int(discount_percent)
    price=int(price)
    if(discount_percent>20):
        price=price-(price*discount_percent/100)
        return price
    else:
        return price
    



price=input("Enter the price:")
percent=input("Enter the discount percent:")
print(calculate_discount(price,percent))

        
        
    