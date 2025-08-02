from django.shortcuts import render,HttpResponse,redirect
from home.models import Contact
from blog.models import Post
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout

def home(request):
    post=Post.objects.all().order_by("-views")[:3]
    return render(request,"home/home.html",{"posts":post})

def about(request):
    return render(request,"home/about.html")

def contact(request):
    if(request.method=="POST"):
        name=request.POST['name']
        email=request.POST['email']
        phone=request.POST['phone']
        content=request.POST['content']
        if(name=="" or len(name)<2 or len(email)<3 or len(phone)<9 or len(content)<4):
            messages.error(request,"Please fill the form correctly")
        else:
            contact=Contact(name=name,email=email,content=content,phone=phone)
            contact.save()
            messages.success(request,"Form successfully submiitted we will reach you soon")
    return render(request,"home/contact.html")

def search(request):
    query=request.GET['query']
    if(len(query)>78):
        allposts=Post.objects.none()
    else:
        allpostsTitle=Post.objects.filter(title__icontains=query)
        allpostsDesc=Post.objects.filter(desc__icontains=query)
        allposts=allpostsTitle.union(allpostsDesc)
    if(allposts.count()==0):
            messages.error(request,"Please enter correct query")
    return render(request,"home/search.html",{"allposts":allposts,"query":query})

def handleSignup(request):
    if(request.method=="POST"):
        username=request.POST['username']
        fname=request.POST['fname']
        lname=request.POST['lname']
        email=request.POST['email']
        password1=request.POST['password1']
        password2=request.POST['password2']
        #username must be under 10chars
        if(len(username)>10):
            messages.error(request,"username must be under 10 characters")
            return redirect('/')
        #username must be alphanumeric
        if(not username.isalnum()):
            messages.error(request,"username must contain numbers and letters")
            return redirect('Home')
        #passwords check
        if password1 != password2:
            messages.error(request, "Passwords do not match.")
            return redirect("/signup")

        #checks for errorneous inputs
        myuser=User.objects.create_user(username,email,password1)
        myuser.first_name=fname
        myuser.last_name=lname
        myuser.save()
        login(request,myuser)
        messages.success(request,"Your iCoder account has been created successfully")
        return redirect("/")
    else:
        return HttpResponse("ERROR 404")

def handleLogin(request):
    if(request.method=="POST"):
        username=request.POST['loginusername']
        password=request.POST['loginpassword']
        user=authenticate(username=username,password=password)
        if(user is not None):
            login(request,user)
            messages.success(request,"Your iCoder account has been Login  successfully")
            return redirect("/")
        else:
            messages.error(request,"Invalid Credentials")
            return redirect("/")

    else:
        return HttpResponse("ERROR 404")

def handleLogout(request):
    logout(request)
    messages.success(request,"Your account had been  Logged Out successfully")
    return redirect("/")



        