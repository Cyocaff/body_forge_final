from django.urls import path
from django.contrib import admin
from . import views

urlpatterns = [
    path('admin', admin.site.urls),
    path('api/request_register_key_creation',views.generate_register_key.as_view()),
    path('test',views.register_user.as_view()),
    path('<path:path>',views.handle_views),
]
