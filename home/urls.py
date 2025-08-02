from django.urls import path
from home import views
from django.contrib import admin
admin.site.site_header="iCoder Admin Panel"
admin.site.site_title="Your Favourite Blogs"
admin.site.index_title="Welcome to iCoder's Blog"

urlpatterns = [
    path("",views.home,name="Home"),
    path("contact/",views.contact,name="contact"),
    path("about/",views.about,name="About"),
    path("search/",views.search,name="search"),
    path("signup/",views.handleSignup,name="signup"),
    path("login/",views.handleLogin,name="login"),
    path("logout/",views.handleLogout,name="login")

]

