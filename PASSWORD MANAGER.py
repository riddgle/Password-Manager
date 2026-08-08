accounts=[]
def menu():
    print("===========PASSWORD MANAGER==========")
    print("1.Add accounts")
    print("2.View accounts")
    print("3.Search accounts")
    print("4.Delete accounts")
    print("5.Edit password")
    print("0.Exit")
 
def choose():
    while True:
        try:
            choose = int(input("Choose a number:"))
            return choose
        except:
            print("Please choose a number again!")
def create_account():
    account = {"website":input("add_website"),
                "username":input("add_username"),
                "password":input("add_password"),
                }
    return account
def add_accounts():
    new_accounts= create_account()
    accounts.append(new_accounts)
    
def view_accounts():
    for account in accounts:
        print("==========CREATE ACCOUNT==========")
        print(account["website"])
        print(account["username"])
        print(account["password"])
        print("======================")
def search_account():
    website_unknown = input("search_website")
    for account in accounts:
        if account["website"]==website_unknown:
            print (account)
def delete_account():
    website_to_delete = input("Website to delete: ")
    for index,account in enumerate(accounts):
        if account['website']==website_to_delete:
            accounts.pop(index)
def edit_password():
    website_to_edit = input("Website: ")
    for account in accounts:
        if account["website"] == website_to_edit:
            new_password = input("New password: ")
            account["password"] = new_password
menu()
user_choice = choose()

while user_choice != 0:
    if user_choice == 1:
        add_accounts()
    elif user_choice == 2:
        view_accounts()
    elif user_choice == 3:
        search_account()
    elif user_choice == 4:
        delete_account()
    elif user_choice == 5:
        edit_password()
    else:
        print("Please try again!")

    user_choice = choose()

print("Thanks for using the app")
        
    

    
