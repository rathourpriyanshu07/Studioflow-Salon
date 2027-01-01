from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from django.contrib.auth import views as auth_views
from salon import views as salon_views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("services/", include("services.urls")),
    path("staff/", include("staff.urls")),
    path("appointments/", include("appointments.urls")),
    path("customers/", include("customers.urls")),
    path("login/", auth_views.LoginView.as_view(template_name="salon/login.html"), name="login"),
    path("register/", salon_views.register, name="register"),
    path("", include("salon.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
