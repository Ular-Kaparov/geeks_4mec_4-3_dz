from django.urls import path
from .views import site_setting_view

urlpatterns = [
    path('', site_setting_view, name='site_settings'),

]