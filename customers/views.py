from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render
from .models import Customer


@login_required
def profile(request):
    customer, _ = Customer.objects.get_or_create(user=request.user)
    appointments = customer.appointments.select_related("service", "staff_member")
    return render(request, "customers/profile.html", {"customer": customer, "appointments": appointments})
