products = {"Mouse":500, "keyboard":700, "Mobile":40000 , "laptop":100000,"Earbuds":500}
addToCart = {}

while True:
    print("--------WELL COME TO OUR E_COMMERCE WEBSITE-------")
    print("Press 1 : Add product into cart :")
    print("Press 2 : Delete Product from the cart :")
    print("Press 3 : To search our products :")
    print("Press 4 : To Display Your Cart : ")
    print("Press 5 : To Display Our Products :")
    print("Press 6 : To exit !")

    choice = input("Enter Your Choice : ")

    if choice == "1":
        name = input("Enter Product Name: ")
        price = input("Enter the price : ") 
        addToCart[name] = price
        print("Product Add To Cart Successfully")

    elif choice == "2":
        if addToCart:
            name=input("Enter product name to delete : ")
            if name in addToCart:
                del addToCart[name]
                print("Product Deleted Successfully")
            else:
                print("Product not found")
        else:
            print("Your Cart is Empty !....")

    elif choice == "3":
        name = input("Enter product name to search : ")
        if name in products:
            print(products[name])
        else:
            print("Product is not found !")

    elif choice == "4":
        if addToCart:
            print("---Your Cart---")
            for name,price in addToCart.items():
                print(name,": Rs.",price)
        else:
            print("Your Cart Is Empty !")        


    elif choice == "5":
        print("------Our Products Are-------")
        for key,value in products.items():
            print(key,": Rs.",value)     


    elif choice=="6":
        print("Thank You For Comming in our E-Commerce website !!...")
        break
    else:
        print("Invalid choice")