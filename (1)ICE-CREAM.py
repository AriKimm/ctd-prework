# This script allows you to order ice cream then calculates the total price.
price= 1
cone_price= 0

name= (input("Enter your name: "))
print("Hello " +name+ ", welcome to our Ice Cream Shop :)🍦")
flavors= ["Chocolate", "Rainbow", "Coffee", "Oreo"]
flavor= (input("Please choose ONE flavor: Chocolate, Oreo, Coffee, or Rainbow: "))
if flavor in flavors:
    print("Great choice!")
    scoops= int(input("How many scoops? (1-4) "))
    if scoops < 1:
        print ("Sorry, must have at least 1 scoop.")
    elif scoops > 4:
        print ("Sorry, max scoops is 4.")
    else:
        if scoops== 1:
            price= price *2
        elif scoops== 2:
            price= price *4
        elif scoops== 3:
            price= price *6
        elif scoops== 4:
            price= price *8

        cone= input("Would you like a cone? (yes/no)? ")
        if cone == "yes":
            cone_price= cone_price +.25
        else:
            cone_price

        final_price= str(price + cone_price)
        print("Here is your " +flavor+ " Ice Cream. Your total will be $" + final_price+ "\nThanks for coming!")

else:
    print("Sorry, that flavor isn't avaliable :(" "\nor please choose only one flavor :)")

