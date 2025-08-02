from django.shortcuts import HttpResponse, render,redirect
from blog.models import Post,BlogComment
from django.contrib import messages

# Create your views here.
def blogHome(request):
    posts=Post.objects.all()
    return render(request,"blog/blogHome.html",{"allposts":posts})
def blogPost(request,slug):
    post=Post.objects.filter(slug=slug).first()
    post.views+=1
    post.save()
    comments = BlogComment.objects.filter(post=post, parent__isnull=True)
    replies = BlogComment.objects.filter(post=post, parent__isnull=False)
    d={}
    for reply in replies:
         if(reply.parent.sno not  in d.keys()):
              d[reply.parent.sno]=[reply]
         else:
              d[reply.parent.sno].append(reply)
    return render(request,"blog/blogPost.html",{"post":post,"comments":comments,"user":request.user,"replydict":d})

def postComment(request):
    if(request.method=="POST"):
        comment=request.POST['comment']
        user=request.user 
        postsno=request.POST['post'] 
        post=Post.objects.get(sno=postsno)
        parentSno=request.POST['parentSno']
        if(parentSno==""):
                comment=BlogComment(user=user,comment=comment,post=post)
                comment.save()
                messages.success(request,"Your comment has been posted successfully")
        else:
            parent=BlogComment.objects.get(sno=parentSno)
            comment=BlogComment(user=user,comment=comment,post=post,parent=parent)
            comment.save()
            messages.success(request,"Your Reply has been posted successfully")

    return redirect(f"/blog/{post.slug}")
        
