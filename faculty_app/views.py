from django.shortcuts import render 
from .models import Professor, Programs, Department

def main_page(request):
    return render(request, 'main_page.html')

def programs(request):
    programs = Programs.objects.all()
    return render(request, 'programs.html', {'programs': programs})

def departments(request):
    departments = Department.objects.all()
    return render(request, 'departments.html', {'departments': departments})

def program_detail(request, id):
    program = Programs.objects.get(id=id)
    return render(request, 'program_details.html', {'program': program})

def department_detail(request, id):
    department = Department.objects.get(id=id)
    return render(request, 'department_details.html', {'department': department})
