from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.page, {"page_name": "about"}, name="about"),
    path("service/", views.page, {"page_name": "service"}, name="service"),
    path("staff/", views.page, {"page_name": "staff"}, name="staff"),
    path("barber/", views.page, {"page_name": "staff"}, name="barber"),
    path("contact/", views.contact, name="contact"),
    path("login/", auth_views.LoginView.as_view(template_name="salon/login.html"), name="login"),
    path("register/", views.register, name="register"),
]