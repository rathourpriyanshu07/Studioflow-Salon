from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("service/", views.services_overview, name="service"),
    path("staff/", views.staff_intro, name="staff"),
    path("barber/", views.staff_intro, name="barber"),
    path("contact/", views.contact, name="contact"),
    path("login/", auth_views.LoginView.as_view(template_name="salon/login.html"), name="login"),
    path("register/", views.register, name="register"),
]
