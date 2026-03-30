from django.shortcuts import render, redirect
from .models import Contact, About, Author, Blog
from .forms import ContactForm


def index(request):
    return render(request, 'index.html')


def about(request):
    about = About.objects.all()
    author = Author.objects.all()
    context = {
        'about': about,
        'author': author,
    }
    return render(request, 'about.html', context)

def contact(request):
    form = ContactForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('.')
    return render(request, 'contact.html')


def article(request):
    blogs = Blog.objects.filter(is_published=True)
    author = Author.objects.all()
    context = {
        'blogs': blogs,
        'author': author,
    }
    return render(request, 'blog.html', context)

def article_detail(request, pk):
    blog = Blog.objects.get(id=pk)
    author = Author.objects.all()
    context = {
        'blog': blog,
        'author': author,
    }
    return render(request, 'blog-single.html', context)
