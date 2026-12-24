from django.shortcuts import render
from django.shortcuts import render, get_object_or_404,redirect
from .models import Post
from .forms import CommentForm

# Create your views here.
from .models import Post
def post_list(request):
    posts = Post.objects.filter(status='published').order_by('-created_at')
    return render(request,"blog/post_list.html",{"posts":posts})

def post_detail(request, slug):
    post = get_object_or_404(Post,slug=slug,status='published')
    form=CommentForm()
    if request.method=="POST":
        form=CommentForm(request.POST)
        if form.is_valid():
            comment=form.save(commit=False)
            comment.post=post
            comment.save()
            return redirect('post_detail',slug=post.slug)
    comments=post.comments.filter(is_active=True)
    return render (request,'blog/post_detail.html',{"post":post,"form":form,"comments":comments,})

                  
