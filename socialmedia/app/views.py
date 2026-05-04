from django.shortcuts import render, redirect
from .models import Post
from django.contrib.auth.decorators import login_required
from .models import Comment

def add_comment(request, id):
    post = Post.objects.get(id=id)
    if request.method == 'POST':
        text = request.POST['text']
        Comment.objects.create(user=request.user, post=post, text=text)
    return redirect('/')
def home(request):
    posts = Post.objects.all()
    return render(request, 'home.html', {'posts': posts})

@login_required
def add_post(request):
    if request.method == 'POST':
        content = request.POST['content']
        Post.objects.create(user=request.user, content=content)
        return redirect('/')
    return render(request, 'add_post.html')
from .models import Post, Like

def like_post(request, id):
    post = Post.objects.get(id=id)
    Like.objects.get_or_create(user=request.user, post=post)
    return redirect('/')