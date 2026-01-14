class UseAccount:
    def __init__(self, username, email, password):
        self.username = username
        self.email = email
        self.__password = password

    def set_password(self,new_password):
        self.__password = new_password
        print("Пароль успешно изменён")

    def check_password(self,password):
        return password == self.__password

user1 = UseAccount("Roman","abs@gmail.com","roman123")
print(f"Создан пользователь: {user1.username}")
print("Проверка пароля 'roman123'",user1.check_password("roman123"))
user1.set_password("roman321")
print("Проверка нового пароля 'roman321'",user1.check_password("roman321"))