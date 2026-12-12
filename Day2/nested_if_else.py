account = "saving";
pin = 1234;
balance = 5000;
withdraw = 3000;
if pin == 1234 : 
    if balance>withdraw :
        print("Amount withdrawl succesfully !");
    else :
        print("Insufficient Amount !");
else :
    print("Invalid Pin !")