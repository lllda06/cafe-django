from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from booking.forms import ReservationForm
from booking.models import Table, Reservation

def home(request):
    return render(request, 'home.html')

def tables_list(request):
    tables = Table.objects.all()
    min_seats = request.GET.get('seats')
    if min_seats:
        tables = tables.filter(seats__gte=int(min_seats))
    return render(request, 'tables_list.html', {'tables':tables})



@login_required
def create_reservation(request):
    table_id = request.GET.get('table')  # ловим ?table=1
    table = None

    if table_id:
        table = get_object_or_404(Table, pk=table_id)

    if request.method == 'POST':
        form = ReservationForm(request.POST, user=request.user)
        if form.is_valid():
            reservation = form.save(commit=False)
            reservation.user = request.user
            if table:
                reservation.table = table
            reservation.save()
            return redirect('my_reservations')
    else:
        form = ReservationForm(user=request.user, initial={'table': table})

    return render(request, 'reservation_form.html', {'form': form, 'table': table})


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
