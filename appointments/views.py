from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from customers.models import Customer
from .forms import AppointmentForm


@login_required
def appointment_list(request):
    customer = Customer.objects.filter(user=request.user).first()
    appointments = customer.appointments.select_related("service", "staff_member") if customer else []
    return render(request, "appointments/appointment_list.html", {"appointments": appointments})


def appointment_create(request):
    form = AppointmentForm(request.POST or None)
    if request.user.is_authenticated:
        form.fields["contact_name"].initial = request.user.get_full_name() or request.user.get_username()
        form.fields["contact_email"].initial = request.user.email
    if request.method == "POST" and form.is_valid():
        appointment = form.save(commit=False)
        if request.user.is_authenticated:
            appointment.customer, _ = Customer.objects.get_or_create(user=request.user)
        appointment.save()
        messages.success(request, "Your appointment request has been received. The salon will contact you to confirm it.")
        return redirect("appointments:received")
    return render(request, "appointments/appointment_form.html", {"form": form})


def appointment_received(request):
    return render(request, "appointments/appointment_received.html")
