from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

from .models import Post, Comment


def post_list(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'mini_blog/list.html', {'posts': posts})


def post_detail(request, id):
    post = get_object_or_404(Post, id=id)
    comments = post.comments.all()
    return render(request, 'mini_blog/detail.html', {
        'post': post,
        'comments': comments
    })


@login_required
def post_create(request):
    if request.method == "POST":
        title = request.POST.get("title")
        content = request.POST.get("content")

        Post.objects.create(
            title=title,
            content=content,
            author=request.user
        )
        return redirect('mini_blogs:post_list')

    return render(request, 'mini_blog/create.html')


@login_required
def post_delete(request, id):
    post = get_object_or_404(Post, id=id)

    if request.user == post.author:
        post.delete()

    return redirect('mini_blogs:post_list')


@login_required
def add_comment(request, id):
    post = get_object_or_404(Post, id=id)

    if request.method == "POST":
        text = request.POST.get("text")
        if text:
            Comment.objects.create(
                post=post,
                user=request.user,
                text=text
            )
    return redirect('mini_blogs:post_detail', id=id)