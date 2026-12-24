
from django.contrib import admin
from django.urls import path

from .views import ci_test

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', ci_test),

]
