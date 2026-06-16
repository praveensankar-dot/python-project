# concession stand program
menu = {"pizza":3.00,"nachos":2.50,"soda":1.00,"candy":0.75,"hot dog":2.00,"popcorn":1.50,"pretzel":1.25,"ice cream":2.25}
cart=[]
total=0
print("-----------------------------------------")
print("Welcome to the concession stand!")
print("-----------------------------------------")
print("here is the menu:")
for key,value in menu.items():
    print(f"{key}: ${value:.2f}")
print("-----------------------------------------")   
while True:
    food=input("select an item from the menu (q to quit)").lower()
    if food == "q":
        break
    elif menu.get(food) is not None:
        cart.append(food)
print("------------------------------------------")
print("your order:")
for food in cart:
    total+=menu.get(food)
    print(food,end="")
print()    
print(f"\ntotal: ${total:.2f}")    
