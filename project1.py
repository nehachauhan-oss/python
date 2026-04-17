# Expense Tracker  Project 

expensesList = [] # list of expense in form of dictionary 
print("welcome to Expense Tracker : khrcha kam kiya kro  ")

while True:
    print("=====MENU=====")
    print("1.Add Expense ")
    print("2.View All Expense ")
    print("3.View Total Khrcha ")
    print("4.Exit ")

    choice=int(input ("please enter your choice :"))

 # ADD Expense 
    if(choice == 1):
        date = input ("kis date par khrcha kiya tha ?:")
        category = input ("kis type khrcha kiya ?(food,travel,makeup,books):")
        description = input ("aur detail dedo :")
        amount = float (input("enter the amount :"))

        expenses ={
            "date":date,
            "category":category,
            "description":description,
            "amount":amount, 
        }

        expensesList.append(expenses)
        print("\n DONE bro . Expense is added succesfully")

 # 2. VIEW ALL EXPENSE 
    elif(choice == 2):
        if( len(expensesList)==0 ):
            print("No Expense Added. Jao pehle khrcha kro.")
        else:
            print("====ye y apka sara expense ====")
            count=1
            for eachkhrcha in expensesList:
                print( f" khrcha number {count} -> {eachkhrcha["date"]}, { eachkhrcha["category"]},")
                count=count+1

 # 3. View Total Spending 
    elif(choice == 3):
        total = 0
        for eachkhrcha in expensesList:
            total =total + eachkhrcha["amount"]

            print("\n TOTAL KHRCHA =", total)

 #4. EXIT
    elif(choice==4):
        print("Dhanyawad aapka humara system use kiya ")
        break

    else:
        print("INVALID CHOICE . TRY AGAIN ")

