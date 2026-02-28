from django.shortcuts import render
from django.shortcuts import redirect
from accounts.forms import RegisterForm, LoginForm
from django.contrib.auth import login, logout
from accounts.utils import login_required


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            return redirect('mini_blogs:post_list')
        return render(request, 'register.html', {'form': form})

    form = RegisterForm()
    return render(request, 'register.html', {'form': form})

def login_page(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            user = form.cleaned_data.get('user')
            login(request, user)
            return redirect('mini_blogs:post_list')
        else:
            return render(request, 'login.html', {'form': form})

    else:
        form = LoginForm()
        return render(request, 'login.html', {'form': form})

@login_required
def logout_page(request):
    logout(request)
    return redirect('accounts:login')