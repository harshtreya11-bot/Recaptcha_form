from django.shortcuts import render, HttpResponse
from .forms  import contactForm

# Create your views here.
def contact(request):
    if request.method == 'POST':
        form = contactForm(request.POST)
        if form.is_valid():
            return HttpResponse("Yeah! you are Human.")
        else:
            return HttpResponse("OOps ! You are not passed the test.")
    else:
        form = contactForm()
    return render(request, 'contact.html', {'form': form})    