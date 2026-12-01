from django.shortcuts import render, redirect, get_object_or_404
# FIXED: Importing both models from .models, and forms from .forms
from .models import RegisterModel, RegisterFormModel ,RegisterViewModel
from .forms import RequestForm, UpdateForm,RequestViewForm
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages

def welcomepage(request):
    return render(request, "welcomepage.html")

def application(request):
    return render(request, "application.html")

def register(request):
    if request.method == "POST":
        fullname = request.POST.get("fullname")
        date_of_birth = request.POST.get("date_of_birth")
        phone_number = request.POST.get("phone_number")
        email = request.POST.get("email")
        password = request.POST.get("password")
        initial_deposit = request.POST.get("initial_deposit")
        gender = request.POST.get("gender")
        monthly_income = request.POST.get("monthly_income")
        address = request.POST.get("address")

        mydata = RegisterModel(
            fullname=fullname,
            date_of_birth=date_of_birth,
            phone_number=phone_number,
            email=email,
            password=password,
            initial_deposit=initial_deposit,
            gender=gender,
            monthly_income=monthly_income,
            address=address
        )
        mydata.save()
        print("saved successfully..")
    return render(request, "register.html")

def dashboard(request):
    mydata = RegisterModel.objects.all()
    return render(request, "dashboard.html", {"mydata": mydata})

def update(request, id):
    data = RegisterModel.objects.get(id=id)
    if request.method == "POST":
        data.fullname = request.POST.get("fullname")
        data.date_of_birth = request.POST.get("date_of_birth")
        data.phone_number = request.POST.get("phone_number")
        data.email = request.POST.get("email")
        data.password = request.POST.get("password")
        data.initial_deposit = request.POST.get("initial_deposit")
        data.gender = request.POST.get("gender")
        data.monthly_income = request.POST.get("monthly_income")
        data.address = request.POST.get("address")

        data.save()
        print("successfully updated..")
    return render(request, "update.html", {"data": data})

def login(request):
    if request.method == "POST":
        fullname = request.POST.get("fullname")
        password = request.POST.get("password")

        data = RegisterModel(fullname=fullname, password=password)
        if data:
            print("Redirected to welcomepage... \n")
            return redirect("welcomepage")
    return render(request, "login.html")    



def Signin(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        data = RegisterViewModel(email=email, password=password)
        if data:
            print("Redirected to dashboard... \n")
            return redirect("dashboard")
    return render(request, "signin.html")  
 
def registerform(request):
    if request.method == "POST":
        form = RequestForm(request.POST)
        if form.is_valid():
            form.save()
            print("successfully saved..")
    else:
        form = RequestForm() 
    return render(request, "registerform.html", {"form": form})

def updateform(request, id):
    # FIXED: Changed RegisterFormModel to the correct model variable
    user = get_object_or_404(RegisterFormModel, id=id)
    if request.method == "POST":
        # FIXED: Uses capital 'UpdateForm'
        form = UpdateForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            print("successfully updated..")
            # FIXED: Typo in redirect ("dashbord" -> "dashboard")
            return redirect("dashboard")
    else:  
        # FIXED: Uses capital 'UpdateForm'
        form = UpdateForm(instance=user)
        
    # FIXED: Changed "update_list.html" to "updateform.html" to match your actual file
    return render(request, "updateform.html", {"data": form})

def dashboardform(request):
    data = RegisterFormModel.objects.all()
    return render(request, "dashboard.html", {"data": data})


def employeeregister(request):
    if request.method == "POST":
        form = RequestViewForm(request.POST)
        if form.is_valid():
            user =form.save()
            fullname = form.cleaned_data["fullname"]
            email = form.cleaned_data["email"]
            print("successfully saved..")

# EMAIL PART
            subject = "Registration Successfull @SCOPE BANK"

            message = f"""
                        hello{fullname}, your employee  registration has sucessfully completed @ SCOPE BANK.

                        Thank You !
                    """
            send_mail(subject,message,settings.DEFAULT_FROM_EMAIL,[email],fail_silently=False)
            messages.success(request,"Registration successfull")
    else:
        form=RequestViewForm() 
    return render(request,"employeeregister.html",{"form":form})