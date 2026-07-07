from django.shortcuts import render,redirect
from .models import *
from .forms import *

def home(request):
    return render(request,'home.html')

def register(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('/')
    return render(request,'register.html',{'form':form})

def login(request):
    if request.method=='POST':
        email=request.POST['email']
        password=request.POST['password']
        try:
            u=User.objects.get(email=email)
            if u.check_password_custom(password):
                request.session['uid']=u.id
                return redirect('/dashboard/')
        except:
            pass
    return render(request,'login.html')

def dashboard(request):
    u=User.objects.get(id=request.session['uid'])

    if u.role=='DONOR':
        data=Donation.objects.filter(donor=u)
        return render(request,'donor.html',{'data':data})

    elif u.role=='NGO':
        data=Donation.objects.all()
        return render(request,'ngo.html',{'data':data})

    else:
        return render(request,'orphan.html')

def create(request):
    u=User.objects.get(id=request.session['uid'])
    form=DonationForm(request.POST or None)
    if form.is_valid():
        d=form.save(commit=False)
        d.donor=u
        d.save()
        return redirect('/dashboard/')
    return render(request,'create.html',{'form':form})