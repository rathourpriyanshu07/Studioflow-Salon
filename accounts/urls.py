from django.contrib.auth import views as auth_views
from django.urls import path
from salon.views import register

app_name = "accounts"

urlpatterns = [
    path("login/", auth_views.LoginView.as_view(template_name="salon/login.html"), name="login"),
    path("register/", register, name="register"),
    path("logout/", auth_views.LogoutView.as_view(next_page="home"), name="logout"),
]
