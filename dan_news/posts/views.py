from django.shortcuts import render
from django.http import HttpResponse
from .models import Post, Category
from .forms import PostForm

# Create your views here.
def posts_list_news(request):
    posts = Post.objects.all()
    context = {'posts': posts}
    return render(request, 'catalog.html', context = context)

def posts_details(request, id):
    post = Post.objects.get(id = id)
    context = {'post': post}
    return render(request, 'details.html', context = context)


def posts_categories(request, id):
    category = Category.objects.get(id = id)
    posts = Post.objects.filter(category = category)
    context = {'posts': posts , 'category': category}
    return render(request, 'categories.html', context = context)

def post_create(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
    else:
        form = PostForm()
    context = {"form": form}
    return render(request, 'create_post.html', context = context)
