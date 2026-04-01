from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from .forms import AssessmentForm
from .forms import RegisterForm
from .models import Assessment
from .ml_model import predict


def dashboard(request):

    total = Assessment.objects.count()

    high = Assessment.objects.filter(result="High Risk").count()

    moderate = Assessment.objects.filter(result="Moderate Stress").count()

    return render(request,'dashboard.html',{
        'total':total,
        'high':high,
        'moderate':moderate
    })


@login_required
def delete_history(request):
    Assessment.objects.filter(user=request.user).delete()
    return redirect('dashboard')


def register(request):

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('login')

    else:

        form = RegisterForm()

    return render(request, "register.html", {"form": form})


def user_login(request):

    if request.method == "POST":

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "login.html")


def user_logout(request):

    logout(request)

    return redirect('login')


@login_required(login_url='login')
def assessment(request):

    form = AssessmentForm()

    if request.method == "POST":

        form = AssessmentForm(request.POST)

        if form.is_valid():

            age = form.cleaned_data['age']
            gender = form.cleaned_data['gender']
            family = form.cleaned_data['family_history']
            work = form.cleaned_data['work_interfere']
            benefits = form.cleaned_data['benefits']
            care = form.cleaned_data['care_options']
            anon = form.cleaned_data['anonymity']
            leave = form.cleaned_data['leave']

            result = predict(age, gender, family, work, benefits, care, anon, leave)

            Assessment.objects.create(
                user=request.user,
                age=age,
                gender=gender,
                family_history=family,
                work_interfere=work,
                benefits=benefits,
                care_options=care,
                anonymity=anon,
                leave=leave,
                result=result
            )

            return render(request, "result.html", {"result": result})

    return render(request, "assessment.html", {"form": form})



@login_required
def analytics(request):

    data = Assessment.objects.filter(user=request.user)

    return render(request, "analytics.html", {
        "data": data
    })



@login_required
def dashboard(request):

    user_data = Assessment.objects.filter(user=request.user)

    total = user_data.count()

    high = user_data.filter(result="High Mental Health Risk").count()

    moderate = user_data.filter(result="Moderate Mental Health Risk").count()

    low = user_data.filter(result="Low Mental Health Risk").count()

    return render(request, "dashboard.html", {
        "total": total,
        "high": high,
        "moderate": moderate,
        "low": low
    })

def home(request):
    return render(request,"home.html")