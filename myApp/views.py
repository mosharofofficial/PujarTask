from django.shortcuts import render, redirect
from myApp.models import *


def indexPage(req):
    if req.method == "POST":
        DepartmentModel(
            department_name=req.POST.get('dept')
        ).save()

    context = {
        'depts': DepartmentModel.objects.all(),
    }
    return render(req, 'index.html', context)


def employeePage(req):
    if req.method == "POST":

        dept = DepartmentModel.objects.get(
            department_name=req.POST.get('dept'))

        EmployeeModel(
            employee_name=req.POST.get('name'),
            department=dept,
            designation=req.POST.get('designation'),
            salary=req.POST.get('salary'),
        ).save()
        redirect('empPage')

    context = {
        'depts': DepartmentModel.objects.all(),
        'employees': EmployeeModel.objects.all()
    }
    return render(req, 'employees.html', context)


def basicInfoPage(req):
    if req.method == "POST":

        BasicInfoModel(
            employee=EmployeeModel.objects.get(
                employee_name=req.POST.get('name')),
            gender=req.POST.get('gender'),
            contact=req.POST.get('contact'),
            address=req.POST.get('address'),
        ).save()
        redirect('empPage')

    context = {
        'info': BasicInfoModel.objects.all()
    }
    return render(req, 'basicInfo.html', context)
