from django.contrib import admin

from .models import (
    client, instructor, payment, class_session,
    client_membership, attendance, register_key
)

admin.site.register([
    client,
    instructor,
    payment,
    class_session,
    client_membership,
    attendance,
    register_key,
])