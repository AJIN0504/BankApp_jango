from django.urls import path
from FBapp import views


urlpatterns = [
    path("",views.welcomepage,name="welcomepage"),
    path("Loans/",views.application,name="Loans"),
    path("register/",views.register,name="register"),
    path("registerform/",views.registerform,name="registerform"),
    path("employeeregister/",views.employeeregister,name= "employeeregister"),
    path("dashboard/",views.dashboard,name="dashboard"),
    path("dashboardform/",views.dashboardform,name="dashboardform"),
    path("update/<int:id>",views.update,name= "update"),
    path("updateform/<int:id>",views.updateform,name= "updateform"),
    path("login/",views.login,name= "login"),
    path("signin/",views.Signin,name="signin")
]