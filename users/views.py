from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import UserProfile

def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserProfile.objects.create(user=user)
            login(request, user)
            return redirect('book_list')
    else:
        form = UserCreationForm()
    return render(request, 'users/signup.html', {'form': form})

def interest_view(request):
    if request.method == 'POST':
        interests = request.POST.get('interests')
        request.user.userprofile.interests = interests
        request.user.userprofile.save()
        return redirect('book_list')
    return render(request, 'users/interests.html')
