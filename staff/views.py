from django.shortcuts import get_object_or_404, render
from .models import StaffMember


def staff_list(request):
    members = StaffMember.objects.filter(is_active=True)
    return render(request, "staff/staff_list.html", {"members": members})


def staff_detail(request, pk):
    member = get_object_or_404(StaffMember, pk=pk, is_active=True)
    return render(request, "staff/staff_detail.html", {"member": member})
