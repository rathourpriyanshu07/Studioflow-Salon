from django.conf import settings
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.core.mail import EmailMessage
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods
from services.models import Service
from .forms import ContactForm
from .models import ContactMessage


def home(request):
    services = Service.objects.filter(is_active=True)[:3]
    return render(request, "salon/index.html", {"services": services})


def about(request):
    return render(request, "salon/about.html")


def services_overview(request):
    services = Service.objects.filter(is_active=True)
    return render(request, "salon/service.html", {"services": services})


def staff_intro(request):
    return render(request, "salon/staff.html")


@require_http_methods(["GET", "POST"])
def contact(request):
    form = ContactForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        data = form.cleaned_data
        ContactMessage.objects.create(**data)
        EmailMessage(
            subject=f"Salon contact: {data['subject']}",
            body=f"From: {data['name']} <{data['email']}>\n\n{data['message']}",
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[settings.CONTACT_EMAIL],
            reply_to=[data["email"]],
        ).send(fail_silently=False)
        messages.success(request, "Thanks! Your message has been sent.")
        return redirect("contact")
    return render(request, "salon/contact.html", {"form": form})


def register(request):
    form = UserCreationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("home")
    return render(request, "salon/signup.html", {"form": form})

