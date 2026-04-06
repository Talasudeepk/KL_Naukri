from django.shortcuts import render, redirect, get_object_or_404
import requests
from django.contrib.auth.hashers import check_password, make_password
from .forms import UserForm, LoginForm
from .models import Useraccount

# Create your views here.
def adminapphomepage(request):
    return render(request,'adminapp/projecthomepage.html')


def printer(request):
    user_input = ""

    if request.method == "POST":
        user_input = request.POST.get("klu")
        print("USER INPUT:", user_input)  # DEBUG LINE

    return render(request, "adminapp/printer.html", {"klu": user_input})

def timetable(request):
    return render(request,'adminapp/timetable.html')
def weather1(request):  
    weather_data = {}
    error_message = ""
    if request.method == "POST":
        city = request.POST.get('city')
        api_key = "52ef28da759ddf520e02305b7f17632c"
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        response = requests.get(url).json()
        if "main" in response:
            weather_data = {
                "city": city,
                "temperature": response["main"]["temp"],
                "description": response["weather"][0]["description"],
                "humidity": response["main"]["humidity"]
            }
        else:
            error_message = "Wrong Input / No City Found"
    return render(request, "adminapp/weather.html", {
        "weather": weather_data,
        "error": error_message
    })


def user_list(request):
    users = Useraccount.objects.all().order_by('firstname', 'lastname')
    return render(request, 'adminapp/user_list.html', {'users': users})


def user_create(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('user_list')
    else:
        form = UserForm()
    return render(request, 'adminapp/user_form.html', {'form': form, 'mode': 'create'})


def user_update(request, email):
    user = get_object_or_404(Useraccount, email=email)
    if request.method == 'POST':
        form = UserForm(request.POST, instance=user)
        form.fields['email'].disabled = True
        form.fields['password'].required = False
        if form.is_valid():
            form.save()
            return redirect('user_list')
    else:
        form = UserForm(instance=user)
        form.fields['email'].disabled = True
        form.fields['password'].required = False
    return render(request, 'adminapp/user_form.html', {'form': form, 'mode': 'update', 'user_obj': user})


def user_delete(request, email):
    user = get_object_or_404(Useraccount, email=email)
    if request.method == 'POST':
        user.delete()
        return redirect('user_list')
    return render(request, 'adminapp/user_confirm_delete.html', {'user_obj': user})


def signup(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            user = form.save()
            request.session['user_email'] = user.email
            request.session['user_role'] = user.role
            return redirect('adminapphomepage')
    else:
        form = UserForm()
    return render(request, 'adminapp/signup.html', {'form': form})


def login_view(request):
    error_message = None
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            user = Useraccount.objects.filter(email=email).first()
            if user and check_password(password, user.password):
                request.session['user_email'] = user.email
                request.session['user_role'] = user.role
                return redirect('adminapphomepage')
            if user and user.password == password:
                user.password = make_password(password)
                user.save(update_fields=['password'])
                request.session['user_email'] = user.email
                request.session['user_role'] = user.role
                return redirect('adminapphomepage')
            error_message = "Invalid email or password."
    else:
        form = LoginForm()
    return render(request, 'adminapp/login.html', {'form': form, 'error': error_message})


def logout_view(request):
    request.session.flush()
    return redirect('login')
