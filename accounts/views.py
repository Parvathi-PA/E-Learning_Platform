from django.shortcuts import render,redirect
from rest_framework.generics import CreateAPIView
from .serializers import RegisterSerializer
from user.models import User
from django.contrib.auth import login,logout,authenticate
from django.contrib import messages

# Create your views here.

class RegisterView(CreateAPIView):
    
    queryset=User.objects.all()
    
    serializer_class=RegisterSerializer
    
def register(request):
    
    if request.method == 'POST':
        
        username = request.POST['username']
        
        password = request.POST['password']
        
        user = User.objects.create_user(username=username, password=password)
        
        messages.success(request, "Account created successfully!")
        return redirect('login')
    
    return render(request, 'account/register.html')

def login_view(request):
    
    if request.method == 'POST':
        
        username = request.POST['username']
        password = request.POST['password']
        
        user = authenticate(request, username=username, password=password)
        
        if user:
            login(request, user)
            
            return redirect('course_list')
        else:
            messages.error(request, "Invalid credentials.")
            
    return render(request, 'login.html')

    
def logout_view(request):
    
    logout(request)
    
    return redirect('login')