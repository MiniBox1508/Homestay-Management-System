from django.shortcuts import render
from django.contrib.auth.decorators import login_required, user_passes_test
from core.models import Guest, Booking
from django.db.models import Q

def is_staff(user):
    return user.is_staff

@login_required
@user_passes_test(is_staff)
def lookup(request):
    query = request.GET.get('q', '')
    guests = None
    if query:
        guests = Guest.objects.filter(
            Q(first_name__icontains=query) | 
            Q(last_name__icontains=query) |
            Q(username__icontains=query) |
            Q(phone_number__icontains=query)
        )
    return render(request, 'core/guest_lookup.html', {'guests': guests, 'query': query})
