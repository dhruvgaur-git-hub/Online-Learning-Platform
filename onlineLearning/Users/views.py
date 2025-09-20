from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm

def signup_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/')  # Redirect to a home page or dashboard
    else:
        form = CustomUserCreationForm()
    return render(request, 'Users/signup.html', {'form': form})
def home(request):
    return render(request, "home.html")