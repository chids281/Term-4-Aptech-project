from django.shortcuts import render, redirect  # type: ignore
from django.contrib.auth import login, logout  # type: ignore
from .forms import CustomUserSignUpForm, CustomLoginForm
from .models import Restaurant, Dish  # type: ignore

def redirect_user_by_role(user):
    if user.role == 'customer':
        return redirect('customer_dashboard')
    elif user.role == 'owner':
        return redirect('owner_dashboard')
    elif user.role == 'admin':
        return redirect('admin_dashboard')
    return redirect('home')


def signup_view(request):
    if request.method == 'POST':
        form = CustomUserSignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect_user_by_role(user)
    else:
        form = CustomUserSignUpForm()

    return render(request, 'accounts/signup.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = CustomLoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect_user_by_role(user)
    else:
        form = CustomLoginForm(request)

    return render(request, 'accounts/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')


def home_view(request):
    return render(request, 'core/home.html')


def customer_dashboard_view(request):
    return render(request, 'core/customer_dashboard.html')


def owner_dashboard_view(request):
    return render(request, 'core/owner_dashboard.html')


def admin_dashboard_view(request):
    return render(request, 'core/admin_dashboard.html')

def orders_view(request):
    return render(request, 'core/orders.html')

def restaurant_detail_view(request, id):
    return render(request, 'core/restaurant_detail.html')