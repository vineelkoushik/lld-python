from user import User
from user_repo import UserRepository

user_obj=User("Vineel",21,"vineelkoushik2005@gmail.com")
userr_repo=UserRepository("userDB","root","root")
user_obj.get_user_info()
userr_repo.save_to_database(user_obj)
