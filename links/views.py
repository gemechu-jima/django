from django.shortcuts import render, redirect, get_object_or_404
from .models import Link
from django.db.models import F
from .forms import LinkForm
# Create your views here.

def index(request):
    context= {
        'title': 'Links Home Page',
        'welcome_message': 'Welcome to the Links Section!',
        'links': Link.objects.all(),
    }
    return render(request, 'links/index.html', context)

def root_link(request, slug):
    link = get_object_or_404(Link, slug=slug)
    Link.objects.filter(pk=link.pk).update(clicks=F('clicks') + 1)
    return redirect(link.url)


def create_link(request):
    if request.method == 'POST':
        form = LinkForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')  # or any success page
    else:
        form = LinkForm()
    
    return render(request, 'links/create_link.html', {'form': form})
