pin=1234
balance=10000
print("welcome to SBI")
print("insert your ATM card")
inserted=int(input("1-yes,0-no"))

if inserted==1:
    user_pin=int(input("enter your PIN"))
    if user_pin==pin:
        print('''
            available languages:
            1.english
            2.hindi
                ''')
    
        languages=int(input("select your above languages"))
        while True:
                print('''
                    1.deposite
                    2.withdraw
                    3.balanace check/mini statement 
                    4.PIN change
                    ''')
                option=int(input("select any one of the option above"))
                if option==1:
                    amount=int(input("feed the cash"))
                    if amount%100==0:
                        print("cash has been accepted")   
                        balance+=amount
                    else:
                        print("invalid cash/feed only multiples of hundreds")
                elif option==2:
                    amount=int(input("enter the amount "))
                    if amount<balance and amount%100==0:
                        print("collect the cash")
                        balance-=amount
                    else:
                        print("no balance/cash is not available")
                elif option==3:
                    print("available balance:",balance)
        
                elif option==4:
                    pin=int(input("enter your new PIN"))
                    print("Your PIN has been Changed successfully!")
                else:
                    ("invalid option")
                    break
            
        else:
            print("You have entered wrong PIN")  
        
  