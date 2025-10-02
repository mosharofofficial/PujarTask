from django.db import models


class DepartmentModel(models.Model):
    department_name = models.CharField(max_length=100)

    def __str__(self):
        return self.department_name


class EmployeeModel(models.Model):

    DESIGNATION_CHOICES = [
        ("Staff", "Staff"),
        ("CEO", "CEO"),
        ("Manager", "Manager"),
        ("Supervisor", "Supervisor"),
    ]

    employee_name = models.CharField(max_length=100)
    department = models.ForeignKey(
        DepartmentModel, on_delete=models.SET_NULL, null=True)
    designation = models.CharField(max_length=15, choices=DESIGNATION_CHOICES)
    salary = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.employee_name}-{self.designation}"


class BasicInfoModel(models.Model):
    employee = models.OneToOneField(EmployeeModel, on_delete=models.CASCADE)
    gender = models.CharField(max_length=10, choices=[('male', 'male'), ('female', 'female')])
    contact = models.CharField(max_length=20)
    address = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.employee.employee_name}-{self.contact}"
