# Following SRP - Handles user-related operations
class User:
    def __init__(self,name,age,email):
        self.name=name
        self.age=age
        self.email=email
    def get_user_info(self):
        print(f"My Name is {self.name} and my age is {self.age} ")
    def is_adult(self)->bool:
        return self.age>=18
    

   