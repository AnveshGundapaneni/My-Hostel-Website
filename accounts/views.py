from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LoginView
from django.contrib.auth.decorators import login_required

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            # username = form.cleaned_data.get('username')
            # password = form.cleaned_data.get('password1')
            # user = authenticate(username=username, password=password)
            # login(request, user)
            return redirect('accounts:login')  # Redirect to a success page
        else:
            print(form.errors)
            # Handle form errors here
    else:
        form = UserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})

class CustomLoginView(LoginView):
    template_name = 'accounts/login.html'
    # redirect_authenticated_user = True

    # def form_valid(self, form):
    #     # Perform any additional actions here
    #     return super().form_valid(form)
# Create your views here.


@login_required
def home(request):
    return render(request, 'accounts/home.html')