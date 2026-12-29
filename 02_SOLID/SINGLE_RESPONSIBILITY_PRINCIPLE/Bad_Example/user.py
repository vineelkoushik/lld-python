#violating SRP (Bad Way)
class User:
    def __init__(self,name,age,email):
        self.name=name
        self.age=age
        self.email=email
    def get_user_info(self):
        print(f"Name is {self.name} and my age is {self.age} ")
    def is_adult(self)->bool:
        return self.age>=18
    def save_to_database(self):
        print(f"{self.name} is getting saved to the Database... ")
    def delete_from_the_database(self):
        print(f"Deleting the user {self.name} from our Database... ")
        
        