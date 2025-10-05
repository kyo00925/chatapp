import os
import random

import django
# from dateutil import tz
from faker import Faker

os.environ.setdefault("DJANGO_SETTINGS_MODULE","chat_app.settings")
django.setup()

from main.models import Talk,User

from faker import Faker
fake = Faker()

users = []
for _ in range(1000):
    users.append(
        User(username=fake.name(),email=fake.email())
    )
User.objects.bulk_create(users,ignore_conflicts=True)
my_id = User.objects.get(username="honoka").id
user_ids = User.objects.exclude(id=my_id).values_list("id",flat=True)

talks =[]
for _ in range(1000):
    sent_talks=Talk(
        message=fake.text(),
        sender_id=my_id,
        receiver_id=random.choice(user_ids),
    )
    received_talks=Talk(
        message=fake.text(),
        sender_id=random.choice(user_ids),
        receiver_id=(my_id),
    )
    talks.append(sent_talks)
    talks.append(received_talks)
Talk.objects.bulk_create(talks,ignore_conflicts=True)