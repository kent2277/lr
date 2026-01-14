class Employee:
    def __init__(self, name, id,employee_type="Сотрудник"):
        self.name = name
        self.id = id
        self.employee_type = employee_type
    def get_info(self):
        return f"{self.employee_type}: Имя {self.name}, id {self.id}"

class Manage(Employee):
    def __init__(self,name, id, department):
        Employee.__init__(self, name, id, "Менеджер")
        self.department = department
    def manage_project(self):
        return f"{self.employee_type}: {self.name}, id: {self.id}, отдел: {self.department}"
    
class Technician(Employee):
    def __init__(self, name, id, specialization):
        Employee.__init__(self,name, id, "Техник")
        self.specialization = specialization
    def perform_maintenance(self):
        return f"{self.employee_type}: {self.name}, id {self.id} выполняет техническое обслуживание в области {self.specialization} "
    
class TechManager(Manage,  Technician):
    def __init__(self, name, id, department,specialization):
        Manage.__init__(self,name=name, id=id, department=department)
        Technician.__init__(self,name=name, id=id, specialization=specialization)
        self.subordinates =[]
    def add_employee(self, employee):
            self.subordinates.append(employee)
    def get_team_info(self):
            if not self.subordinates:
                return "Данные о поченённых не найдены"
            info = "Подчинёные сорудники: \n"
            for emp in self.subordinates:
                info += emp.get_info() + "\n"
            return info
        
emp1 = Employee("Роман", "A001")
print("---Employee---")
print(emp1.get_info())

manager = Manage("Григорий", "A002","Инженер")
print("---Manager---")
print(manager.get_info())
print(manager.manage_project())

tech = Technician("Степан","A003","Базы данных")
print("---Technicisan---")
print(tech.get_info())
print(tech.perform_maintenance())

tech_manager = TechManager("Виталий","A004","IT","кибербезопасность")
print("---TechMnager---")
print(tech_manager.get_info())
print(tech_manager.manage_project())
print(tech_manager.perform_maintenance())

emp2=Employee("Елена","A005")
emp3=Employee("Константин","A006")

tech_manager.add_employee(emp1)
tech_manager.add_employee(emp2)
tech_manager.add_employee(emp3)

print("---Команда TechManager---")
print(tech_manager.get_team_info())