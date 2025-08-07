from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from booking.forms import ReservationForm
from booking.models import Table, Reservation


def table_list(request):
    min_seats = request.GET.get('seats')
    tables = Table.objects.all()
    if min_seats:
        tables = tables.filter(seats__gte=int(min_seats))
    return render(request, 'tables_list.html', {'tables':tables})



@login_required
def create_reservation(request):
    form = ReservationForm(request.POST)
    form.user = request.user
    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            reservation = form.save(commit=False)
            reservation.user = request.user
            reservation.save()
            return redirect('my_reservations')
        else:
            form = ReservationForm()
        return render(request, 'reservation_form.html', {'form':form})

@login_required
def my_reservations(request):
    reservations = Reservation.objects.filter(user=request.user).order_by('-date')
    return render(request, 'my_reservations.html', {'reservations':reservations})

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
        else:
            form = UserCreationForm()
        return render(request, 'register.html', {'form':form})
