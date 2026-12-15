"""
Inheritance allows a new subclass to inherit attributes and methods from an existing superclass. 
This establishes a natural, hierarchical relationship between classes and heavily promotes code reusability.
"""

from enum import StrEnum

class Role(StrEnum):
    SUPER_ADMIN = "super-admin"
    ADMIN = "admin"
    USER = "user"


class User: 
    def __init__(self, username: str, role: Role | str = Role.USER):
        self.username = username
        self.set_role(role)
    
    def set_role(self, role: Role | str):
        try: 
            self.__role = role #Can't be accessed/modified out of this class. 
        except ValueError:
            valid_roles = [element.value for element in Role]
            raise ValueError(f"Invalid role: {role!r}. Must be one from {valid_roles}")
    
    def get_role(self):
        return self.__role
    
    def get_username(self):
        return self.username
    
    def login(self):
        return f"{self.username} has logged in."
    
class Admin(User):
    def __init__(self, username: str, role: Role | str = Role.ADMIN):
        super().__init__(username, role=role)
        
        """
        super() gives a child class direct access to methods and constructors defined in its parent (super) class.
        if you don't user super() here, Admin class will override the User class's __init__
        without super().__init__(...), User.__init__ would never run and self.username & self.__role would never be created. 
        """
    
    def delete_user(self, user_to_delete):
        return f"{self.username} deleted {user_to_delete}"

if __name__ == "__main__":
    user1 = User("Alice")
    print(user1.get_role())
    user1.set_role(Role.ADMIN)
    print(user1.get_role())
    # print(user1.delete_user()) #parent class can't access child class methods. 
    
    admin = Admin("Simba")
    print(admin.get_role())
    
    super_admin = Admin("Bob", role=Role.SUPER_ADMIN)
    print(super_admin.login())
    print(super_admin.delete_user("Rajesh"))
    print(super_admin.get_username())
    print(super_admin.get_role())