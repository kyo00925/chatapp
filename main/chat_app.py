from django import template
from datetime import timedelta
from django.utils import timezone

register = template.Library()

@register.filter
def elapsed_time(dt):
    if not dt:
        return None
    delta = timeone.now() - dt
    zero = timedelta()
    one_hour = timedelta(hours=1)
    one_day = timedelta(days=1)
    one_week = timedelta(days=7)

    if delta < zero:
        raise ValueError("未来の時刻です。")
    