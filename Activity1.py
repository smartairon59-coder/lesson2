snack_name = "chips" # str  - text
price      = 1.50    #folat - decimal
quantity   = 10      #intiger - whole number
is_available = True  #bool  -  True or false

print("snack:", snack_name)
print("price: $", price)
print("In stock:", quantity)
print("Available?", is_available)

# Part 2 - ARITHMETIC OPERATORS
total = price * quantity
print("total value: $", total)
print("sale price:  $", total)
print("Double stock:", total)

#part 3 - COMPARISON OPERATORS

print("Is price under $2?", price < 2)
print("More than 5 is in stock?", price > 5)
print("Is price exactly $1.50?", price, price == 1.50)

#part 4 - STRING OPERATIONS
shop_name = "quick"+""+"Bites"
print("Shop name:", shop_name)
print("Letters in snack time:", len(snack_name))
print("First letter:", snack_name[0])

# Part 5 - SWAPPING VALUES
price_a = 1.50
price_b = 3.00
print("before:", price_a,"and", price_b)

temp    = price_a
price_b = price_b
price_b = temp

print("After", price_a, "and", price_b)


