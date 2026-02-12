#user input

size = input("Enter pizza size (small/large): ")
toppings = int(input("Enter number of toppings: "))
distance = float(input("Enter delivery distance in miles: "))

#calculating the base cost of pizza

if size == "small":
    base_price = 8
elif size == "large":
    base_price = 12
else:
    print("Invalid pizza size selected")
    
#calculating the toppings cost

toppings_cost = toppings * 1 

#calculating the delivery fee

if distance == 0:
    delivery_fee =0
elif distance <=5:
    delivery_fee = 2
else:
    delivery_fee = 2 + (distance - 5)
    
    
#calculating the total cost

total_cost = base_price + toppings_cost + delivery_fee

print("Final Receipt")
print("---------------------------")

print(f"Pizza size: {size}")
print(f"Base Size: ${base_price:.2f}")
print(f"Toppings Cost: ${toppings_cost:.2f}")
print(f"Delivery Fee: {delivery_fee:.2f}")
print("--------------")
print(f"Total Cost: {total_cost:.2f}")
