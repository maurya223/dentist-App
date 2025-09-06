from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login, logout
from .forms import SignupForm
from .models import CustomUser

# Create your views here.

def home_view(request):
    if request.user.is_authenticated:
        if request.user.user_type == "doctor":
            return redirect("doctor_dashboard")
        else:
            return redirect("patient_dashboard")
    else:
        return redirect("login")

#signup_view
def signup_view(request):
    if request.method == "POST":
        form = SignupForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)
            if user.user_type == "doctor":
                return redirect("doctor_dashboard")
            else:
                return redirect("patient_dashboard")
        else:
            return render(request, "account/signup.html", {"form": form})
    else:
        form = SignupForm()
    return render(request, "account/signup.html", {"form": form})

#login_view
def login_view(request):
    error = None
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            if user.user_type == "doctor":
                return redirect("doctor_dashboard")
            else:
                return redirect("patient_dashboard")
        else:
            error = "Invalid username or password."
    return render(request, "account/login.html", {"error": error})

#doctor_dashboard
def doctor_dashboard(request):
    return render(request, "account/doctor_dashboard.html")
#patient_dashboard

def patient_dashboard(request):
    return render(request, "account/patient_dashboard.html")

