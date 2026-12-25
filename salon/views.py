from django.conf import settings
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods

def home(request):
    return render(request, "salon/index.html")

def page(request, page_name):
    return render(request, f"salon/{page_name}.html")

@require_http_methods(["GET", "POST"])
def contact(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        subject = request.POST.get("subject", "").strip()
        body = request.POST.get("message", "").strip()
        if name and email and subject and body:
            send_mail(f"Salon contact: {subject}", f"From: {name} <{email}>\n\n{body}", settings.DEFAULT_FROM_EMAIL, [settings.CONTACT_EMAIL], reply_to=[email], fail_silently=False)
            messages.success(request, "Thanks! Your message has been sent.")
            return redirect("contact")
        messages.error(request, "Please fill in every field.")
    return render(request, "salon/contact.html")


def register(request):
    form = UserCreationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("home")

    return render(request, "salon/signup.html", {"form": form})