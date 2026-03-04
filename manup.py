from datetime import datetime
import json
import os

class Person:
    def __init__(self):
        self.name = None
        self.salary = 0.0
        self.money = {}
        
    """def user_verify(my_user,name):
        if self.name == my_user.name:
            return f"{self.name} already exist/n.Do you want to continue as {self.name}"

        else:
            return "Account Successfully created"""
            #remove all the inputs in the __init__()
    def user(self):
        while True:
            try:
                name = input("What is your name?: ").strip().lower()
                if not name:
                    print("User input is empty")
                    continue
                salary = float(input("What is your income?: "))
                if not salary:
                    print("user input is empty")
                    continue
                if salary < 0:
                    print("Error: must be a positive number")
                    continue
                self.name = name
                self.salary = salary
                return f"Hello , {self.name}"
            except ValueError:
                print( "Error: must be a number")
                continue
            except TypeError:
                print("Error: must be a text")
                continue
            return 
        
             
    def save_save(self):
        filename = f"{self.name}.json"
        if os.path.exists(filename):
            with open(filename,'r') as file:
                user_data = json.load(file)
            print(f"Wlcome back,{self.name}! login successful")
        else:
            print("New user.. Profile Created")
            user_data = {
                "name" : self.name,
                "salary" : self.salary,
                "expenses" : self.money
            }
            with open(filename,'w') as file:
                json.dump(user_data,file,indent=4)
            print(f"Profile created")
        return user_data

    def category_expenses(self):
        try:
            
            while True:
                category = input("What is the Category: ")
                amount = float(input("What is the amount: "))
                
                self.money[category] = self.money.get(category, 0) + amount
                questions = input("Do you want to add more categories? ").strip().lower()
                if questions == "yes":
                   continue
                elif questions == "no":
                    break
                else:
                    print("Please Enter yes or no")
                    continue
                
                
        except ValueError:
            return  "Error: must be a number"
        except TypeError:
            return "Error: must be a text"     
        return self.money 
        
    def total(self):
        total =  sum(self.money.values())
        
        balanced =  self.salary - total
        return f"Total Expenses: {total} \n Balance: {balanced}"


    def deleted(self):
        try:
            question = input("Do you want to delete something? ").strip().lower()
            if question == "yes" :
                quest = input("What file do you want to delete? ").strip().lower()
                filename = f"{self.name}.json"
                if os.path.exists(filename):
                    os.remove(filename)
                else:
                    print("The file does not exist")
            elif question == "no":
                print("OK no problem")
            else:
                print("Your input should be yes or no")
        except TypeError:
            print("Please input a valid text") 
        return "Delete successful"               
    
           
        
    def filters(self):
        try:
            quest = input("Do you want to filter by category?").strip().lower()
            if quest == "yes":
                main = self.money
                filtrate = max(main,key=main.get)
                return filtrate
            elif quest== "no":
                print("Ok thank you very much")
            else:
                print("Enter a valid prompt")
        except TypeError:
            return "Error: Enter text"

p1 = Person() 
p1.user() 
p1.save_save()
p1.category_expenses()
p1.deleted()
print("\n====Final Summary===")

print(f"Hello {p1.name}")
print(f"Your salary is: {p1.salary}")
print("Category")
for cat,amt in p1.money.items():
    print(f"{cat} : {amt}")

print(p1.total())
print(f"Highest expense category: {p1.filters()}")




      


