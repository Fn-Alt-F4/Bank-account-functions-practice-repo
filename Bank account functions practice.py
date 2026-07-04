

#This is a project that is meant to practice functions

#1. Step one, create a login.

username = "edogg"

password = "dogee"

while True:
    typed_username = input("Whats your username?")
    typed_password = input("Whats your password?")
    if typed_username == username and typed_password == password:
        print("Correct username and password, you may precede.")
        break
    else:
        print("Inccorect username or password. Please try again.")

###

#2. Step two, create the accounts.

print("Welcome back Mr. Gwyn.")

checkings_account = "$67,000"

savings_account = "$420,000"

investment_account = "$69,000"

Roth_IRA_account = "$220,000"

print(checkings_account)
print(savings_account)
print(investment_account)
print(Roth_IRA_account)

###

#3. Step two create the functions you are going to use.
# -Show balance()
# -deposite(amount)
# -withdraw(amount)

def show_balance(selected_balance):
    balance1 = checkings_account
    balance2 = savings_account
    balance3 = investment_account
    balance4 = Roth_IRA_account
    if selected_balance == balance1:
        print(checkings_account)
    elif selected_balance == balance2:
        print(savings_account)
    elif selected_balance == balance3:
        print(investment_account)
    elif selected_balance == balance4:
        print(Roth_IRA_account)
    else:
        print("You didnt choose a real account.")

###

def deposite_amount(selected_amount):
    deposite_choice = input("How much are you depositing?")
    if selected_amount == deposite_choice:
        print("We are depositing your funds right now.")
    else:
        print("funds have not been deposited.")

###

def withdraw_amount(selected_amount2):
    withdraw_choice = input("How much are you withdrawing today?")
    if selected_amount2 == withdraw_choice:
        print("We are withdrawing your funds immediatly.")
    elif selected_amount2 > 10000:
        print("Your withdraw ammounts exceed over then thousand dollars. That is our max withdraw limit, please try again with an amount lower then the one selected.")
    else:
        print("You didnt withdraw a proper account.")

###

