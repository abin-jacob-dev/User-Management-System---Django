from django.shortcuts import render, redirect
from django.contrib.auth import login, logout as auth_logout, authenticate
from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.paginator import Paginator
from django.db.models import Q
# from .models import *
from .forms import *
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from django.views.decorators.cache import never_cache

def superadmin_check(user):
    if user.is_superuser:
        return redirect('admin_dashboard')


# def superadmin_check(user):
#     return user.is_superuser


# Create your views here.
@never_cache
@login_required(login_url="login/")
def user_home(request):
    
    return render(request, "accounts/home.html", {"user": request.user})


@never_cache
@user_passes_test(superadmin_check, login_url="/admin_login/")
def admin_dashboard(request):

    print(f"User: {request.user.username}, is_superuser: {request.user.is_superuser}")

    query = request.GET.get("q")
    if query:
        users = User.objects.filter(
            Q(first_name__icontains=query) | Q(email__icontains=query)
        )
    else:
        users = User.objects.filter(is_staff=False)

    users_paginator = Paginator(users, 100)
    page = request.GET.get("page")
    users = users_paginator.get_page(page)

    return render(request, "accounts/admin_dashboard.html", {"users": users})


@user_passes_test(superadmin_check, login_url="/admin_login/")
def edit_user(request, pk):

    user = User.objects.get(id=pk)
    message = ""
    if request.POST:
        name = request.POST.get("name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        is_active = request.POST.get("is_active") == "on"
        is_admin = request.POST.get("is_admin") == "on"
        user.name = name
        user.email = email
        user.is_active = is_active
        user.is_superuser = is_admin
        if password:
            user.password = make_password(password)
        user.save()
        return redirect("admin_dashboard")
    form = UserForm(instance=user)
    return render(request, "accounts/edit_user.html", {"user": user})


@user_passes_test(superadmin_check, login_url="/admin_login/")
def delete_user(request, pk):
    user_id = User.objects.get(id=pk)
    user_id.delete()
    return redirect("admin_dashboard")


@user_passes_test(superadmin_check, login_url="/admin_login/")
def add_user(request):
    message = ""
    if request.POST:
        first_name = request.POST.get("name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        is_active = request.POST.get("is_active") == "on"
        is_admin = request.POST.get("is_admin") == "on"
        if User.objects.filter(email=email).exists():
            message = "Email Already Exists"
        user = User.objects.create_user(
            username=email,
            first_name=first_name,
            email=email,
            password=password,
            is_staff=False,
            is_superuser=False,
            is_active=True,
        )
        user.save()

        return redirect("admin_dashboard")

    return render(request, "accounts/add_user.html", {"message": message})


# def signup(request):
#     if request.method == "POST":
#         form = SignupForm(request.POST)
#         if form.is_valid():
#             name = form.cleaned_data["name"]
#             email = form.cleaned_data["email"]
#             password = form.cleaned_data["password1"]
#             User.objects.create(
#                 name=name, email=email, password=make_password(password)
#             )
#             return redirect("login")


#     form = SignupForm()
#     return render(request, "accounts/signup.html", {"form": form})

@never_cache
def signup(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == "POST":
        first_name = request.POST["name"]
        email = request.POST["email"]
        password = request.POST["password"]
        if User.objects.filter(email=email).exists():
            return render(
                request, "accounts/signup.html", {"message": "Email already Registered"}
            )
        user = User.objects.create_user(
            username=email,
            first_name=first_name,
            email=email,
            password=password,
            is_staff=False,
            is_superuser=False,
            is_active=True,
        )
        
        user.save()
        return redirect("login")
    return render(request, "accounts/signup.html")


# def login(request):
#     if request.method == "POST":
#         form = LoginForm(request.POST)
#         if form.is_valid():
#             email = form.cleaned_data["email"]
#             password = form.cleaned_data["password"]
#             user = User.objects.get(email=email)
#             if user and check_password(password, user.password):
#                 request.session["user_id"] = user.id
#                 return redirect("home")


#     form = LoginForm()
#     return render(request, "accounts/login.html", {"form": form})

# @user_passes_test(user_check)
@never_cache
def user_login(request):
    if request.user.is_authenticated:
        return redirect('home')
    print(request.user.is_active)
    print(request.user.is_staff)
    if request.user.is_staff and request.user.is_active:
        return redirect('home')
    
    if request.method == "POST":
        email = request.POST["email"]
        password = request.POST["password"]
        user = authenticate(request, username=email, password=password)
        if user is not None:
            login(request, user)
            print("Logged in ")
            return redirect("home")
        else:

            return render(request, "accounts/login.html", {"message": "Invalid Login"})
    return render(request, "accounts/login.html")

@never_cache
def user_logout(request):
    auth_logout(request)
    return redirect("login")

@never_cache
def admin_login(request):
    if request.user.is_authenticated and request.user.is_superuser:
        
        return redirect('admin_dashboard')
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():

            email = request.POST["email"]
            password = request.POST["password"]

            user = User.objects.filter(email=email).first()

            if user is not None:
                user = authenticate(request, username=user.username, password=password)
                
                if user is not None:

                    login(request, user)
                    return redirect("admin_dashboard") 
                else:
                 
                    message = "Invalid credentials"
                    return render(request, 'accounts/admin_login.html', {'form': form, 'message': message})
            else:
               
                message = "User with this email does not exist"
                return render(request, 'accounts/admin_login.html', {'form': form, 'message': message})
    else:
        form = LoginForm()

    return render(request, "accounts/admin_login.html", {"form": form})

@never_cache
def admin_logout(request):
    auth_logout(request)
    return redirect("admin_login")
