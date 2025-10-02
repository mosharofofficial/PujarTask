from django.contrib import admin
from django.urls import path
from myApp.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', indexPage, name='home'),
    path('employees', employeePage, name='empPage'),
    path('basic-info', basicInfoPage, name='infoPage'),
]
