from django.shortcuts import render, redirect
from .models import Employerdetails

# Create your views here.
def employerapphomepage(request):
    return render(request,'employerapp/employerhomepage.html')

def crudfunction(request):
    employees = Employerdetails.objects.all()
    context = {
        'employees': employees,
        'selected_emp': None,
        'update_emp': None,
    }
    return render(request,'employerapp/crud.html', context)

def crud_insert(request):
    if request.method == 'POST':
        empid = request.POST.get('empid')
        empname = request.POST.get('empname')
        emploc = request.POST.get('emploc')
        empphone = request.POST.get('empphone')
        empemail = request.POST.get('empemail')
        data = Employerdetails(empid=empid, empname=empname, emploc=emploc, empphone=empphone, empemail=empemail)
        data.save()
        return redirect('crudfunction')
    return redirect('crudfunction')

def read_employee(request):
    employees = Employerdetails.objects.all()   # for dropdown
    selected_emp = None
    if request.method == "POST":
        read_empid = request.POST.get('read_empid')
        selected_emp = Employerdetails.objects.filter(empid=read_empid).first()
    context = {
        'employees': employees,
        'selected_emp': selected_emp
    }
    return render(request,'employerapp/crud.html', context)

def update_employee(request):
    employees = Employerdetails.objects.all()   # for dropdown
    update_emp = None
    message = None
    if request.method == 'POST':
        empid = request.POST.get('empid')
        if not empid:
            message = "Please select an employee ID."
        else:
            update_emp = Employerdetails.objects.filter(empid=empid).first()
            if "fetch" in request.POST:
                pass  # Just fetch the employee details to display in the form
            elif "update" in request.POST:
                if not update_emp:
                    message = "Employee not found."
                elif request.POST.get('empname') is None:
                    message = "Click Fetch before updating."
                else:
                    update_emp.empname = request.POST.get('empname')
                    update_emp.emploc = request.POST.get('emploc')
                    update_emp.empphone = request.POST.get('empphone')
                    update_emp.empemail = request.POST.get('empemail')
                    update_emp.save()
                    update_emp = Employerdetails.objects.filter(empid=empid).first()
                    message = "Employee details updated successfully!"
    context = {
        'employees': employees,
        'update_emp': update_emp,
        'update_msg': message
    }
    return render(request,'employerapp/crud.html', context)

def delete_employee(request):
    employees = Employerdetails.objects.all()
    message = None

    if request.method == "POST":
        empid = request.POST.get("empid")
        emp = Employerdetails.objects.filter(empid=empid).first()

        if emp:
            emp.delete()
            message = f"Employee {empid} deleted successfully"
        else:
            message = "Employee not found"

    context = {
        "employees": employees,
        "delete_msg": message,
        "selected_emp": None,
        "update_emp": None,
    }
    return render(request, "employerapp/crud.html", context)
