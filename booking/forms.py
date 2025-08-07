from datetime import date
from django.utils import timezone

from django import forms
from booking.models import Reservation


class ReservationForm(forms.Form):
    class Meta:
        model = Reservation
        fields = ['table', 'date', 'hour_start', 'hour_end']

    def __init__(
            self,
            data: _DataT | None = None,
            files: _FilesT | None = None,
            auto_id: bool | str = "id_%s",
            prefix: str | None = None,
            initial: Mapping[str, Any] | None = None,
            error_class: type[ErrorList] = ...,
            label_suffix: str | None = None,
            empty_permitted: bool = False,
            field_order: Iterable[str] | None = None,
            use_required_attribute: bool | None = None,
            renderer: BaseRenderer | None = None,
    ):
        super().__init__(data, files, auto_id, prefix, initial, error_class, label_suffix, empty_permitted, field_order,
                         use_required_attribute, renderer)
        self.user = None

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
        if not (8 <= start <= 12 and 8 < end <= 18):
            raise forms.ValidationError('Кафе работает с 8:00 до 18:00')

        overlap = Reservation.objects.filter(
            table=table,
            date=date_,
            hour_start__lt=end, # Бронь начинается раньше нового окончания
            hour_end__gt=start, # Бронь заканчивается позже нового начала
        )
        if overlap.exists():
            raise forms.ValidationError('Этот столик уже забронирован в это время!')
        existing = Reservation.objects.filter(user=self.user, date=date_)
        if existing.exists():
            raise forms.ValidationError('Вы уже бронировали столиу на эту дату')
