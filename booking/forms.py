from datetime import date
from django.utils import timezone

from django import forms
from booking.models import Reservation


class ReservationForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)

    class Meta:
        model = Reservation
        fields = ['table', 'date', 'hour_start', 'hour_end']

        widgets = {
            'table': forms.Select(attrs={
                'class': 'form-select'
            }),
            'date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control'
            }),
            'time': forms.TimeInput(attrs={
                'type': 'time',
                'class': 'form-control'
            }),
        }

    def clean_date(self):
        date_ = self.cleaned_data['date']
        if date_ < timezone.now().date():
            raise forms.ValidationError('Нельзя бронировать на прошедшие даты!')
        return date_
    def clean(self):
        cleaned_data = super().clean()
        table = cleaned_data.get('table')
        date_ = cleaned_data.get('date')
        start = cleaned_data.get('hour_start')
        end = cleaned_data.get('hour_end')
        if not all([table, date_, start, end]):
            return
        if not (8 <= start < 18 and 8 < end <= 18):
            raise forms.ValidationError('Кафе работает с 8:00 до 18:00')
        if start >= end:
            raise forms.ValidationError('Время начала должно быть раньше окончания!')

        overlap = Reservation.objects.filter(
            table=table,
            date=date_,
            hour_start__lt=end, # Бронь начинается раньше нового окончания
            hour_end__gt=start, # Бронь заканчивается позже нового начала
        )
        if overlap.exists():
            raise forms.ValidationError('Этот столик уже забронирован в это время!')
        if self.user:
            existing = Reservation.objects.filter(user=self.user, date=date_)
            if existing.exists():
                raise forms.ValidationError('Вы уже бронировали столик на эту дату')

