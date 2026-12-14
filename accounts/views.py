
from django.shortcuts import render
from .forms import RegistrationForm


def home(request):
    return render(request, 'home.html')


def register(request):

    if request.method == 'POST':
        form = RegistrationForm(request.POST)

        if form.is_valid():
            form.save()

            return render(request, 'register.html', {
                'form': RegistrationForm(),
                'success': True
            })

    else:
        form = RegistrationForm()

    return render(request, 'register.html', {
        'form': form
    })
