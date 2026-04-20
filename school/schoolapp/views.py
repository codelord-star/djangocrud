from django.contrib import messages
from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login,logout
from django.contrib.auth.decorators import login_required
from . forms import StudentForm,RegisterForm
from . models import Student

# Create your views here.
def index(request):
    return render(request,'users/index.html')
#crud
#c-create
@login_required(login_url='login')
def create_student(request):
    form=StudentForm(request.POST or None)

    if request.method =='POST':
        if form.is_valid():
            form.save()
            messages.success(request,'Student created successfully')
            return redirect ('students')

    return render(request,'admin/studentform.html',{'form':form})
#r-read data from database
@login_required(login_url='login')
def students(request):
    records=Student.objects.all
    return render(request,'admin/admindashboard.html',{'records':records})
#u-update existing record
@login_required(login_url='login')
def update_student(request,id):
    student=get_object_or_404(Student,pk=id)
    form=StudentForm(request.POST or None,instance=student)

    if request.method=='POST':
        if form.is_valid():
            form.save()
            messages.success("Student updated successfully")
            return redirect('students')
    
    return render(request,'admin/studentform.html',{'form':form})
#REGISTER
def register_user(request):
    if request.method=='POST':
        form=RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')   
    else:
        form=RegisterForm()     
    return render(request,'users/register.html',{'form':form})
#LOGIN
def login_user(request):
    if request.method=='POST':
        form=AuthenticationForm(request,data=request.POST)
        if form.is_valid():
            user=form.get_user()
            login(request,user)
            if user.is_staff:
                return redirect('students')
            else:
                return redirect('users')
    else:
        form=AuthenticationForm()
    return render(request,'users/login.html',{'form':form})
#LOG OUT
def logout_user(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def user_dashboard(request):
    return render(request,'users/userdashboard.html')
